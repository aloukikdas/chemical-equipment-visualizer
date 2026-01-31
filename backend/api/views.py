from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import Dataset, Equipment
from .serializers import DatasetSerializer, EquipmentSerializer, UserSerializer
import pandas as pd
from django.core.files.base import ContentFile
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import matplotlib.pyplot as plt
import tempfile


class DatasetViewSet(viewsets.ModelViewSet):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Dataset.objects.filter(
            uploaded_by=self.request.user
        ).order_by('-uploaded_at')
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()[:5]  # limit only for listing
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def upload(self, request):
        if 'file' not in request.FILES:
            return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)
        
        csv_file = request.FILES['file']
        
        # Read CSV with pandas
        try:
            df = pd.read_csv(csv_file)
            
            # Validate columns
            required_cols = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
            if not all(col in df.columns for col in required_cols):
                return Response({'error': f'CSV must have columns: {required_cols}'}, 
                                status=status.HTTP_400_BAD_REQUEST)
            
            # Calculate statistics
            total_equipment = len(df)
            avg_flowrate = df['Flowrate'].mean()
            avg_pressure = df['Pressure'].mean()
            avg_temperature = df['Temperature'].mean()
            
            # Create dataset
            dataset = Dataset.objects.create(
                uploaded_by=request.user,
                filename=csv_file.name,
                csv_file=csv_file,
                total_equipment=total_equipment,
                avg_flowrate=avg_flowrate,
                avg_pressure=avg_pressure,
                avg_temperature=avg_temperature
            )
            
            # Create equipment entries
            for _, row in df.iterrows():
                Equipment.objects.create(
                    dataset=dataset,
                    name=row['Equipment Name'],
                    equipment_type=row['Type'],
                    flowrate=row['Flowrate'],
                    pressure=row['Pressure'],
                    temperature=row['Temperature']
                )
            
            # Delete old datasets (keep only last 5)
            old_datasets = Dataset.objects.all()[5:]
            for old in old_datasets:
                old.delete()
            
            return Response(DatasetSerializer(dataset).data, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def generate_pdf(self, request, pk=None):
        dataset = self.get_object()
        
        # Create PDF
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []

        styles = getSampleStyleSheet()

        # -------------------- TITLE --------------------
        elements.append(Paragraph(
            f"<b>Chemical Equipment Report</b><br/>{dataset.filename}",
            styles['Title']
        ))

        elements.append(Paragraph("<br/>", styles['Normal']))

        # -------------------- SUMMARY --------------------
        summary_text = f"""
        <b>Total Equipment:</b> {dataset.total_equipment}<br/>
        <b>Average Flowrate:</b> {dataset.avg_flowrate:.2f}<br/>
        <b>Average Pressure:</b> {dataset.avg_pressure:.2f}<br/>
        <b>Average Temperature:</b> {dataset.avg_temperature:.2f}
        """
        elements.append(Paragraph(summary_text, styles['Normal']))
        elements.append(Paragraph("<br/>", styles['Normal']))

        # -------------------- EQUIPMENT TABLE --------------------
        table_data = [
            ["Name", "Type", "Flowrate", "Pressure", "Temperature"]
        ]

        equipment_qs = dataset.equipment.all()
        for eq in equipment_qs:
            table_data.append([
                eq.name,
                eq.equipment_type,
                f"{eq.flowrate:.2f}",
                f"{eq.pressure:.2f}",
                f"{eq.temperature:.2f}",
            ])

        table = Table(table_data, repeatRows=1)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#4F46E5")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
            ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
        ]))

        elements.append(Paragraph("<b>Equipment Details</b>", styles['Heading2']))
        elements.append(table)
        elements.append(Paragraph("<br/>", styles['Normal']))

        # -------------------- CHARTS --------------------
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmpfile:
            # Pie chart
            types = [e.equipment_type for e in equipment_qs]
            type_counts = pd.Series(types).value_counts()

            plt.figure(figsize=(5, 5))
            type_counts.plot.pie(autopct='%1.1f%%')
            plt.title("Equipment Type Distribution")
            plt.ylabel("")
            plt.tight_layout()
            plt.savefig(tmpfile.name)
            plt.close()

            elements.append(Paragraph("<b>Equipment Type Distribution</b>", styles['Heading2']))
            elements.append(Image(tmpfile.name, width=300, height=300))

        # Build PDF
        doc.build(elements)

        buffer.seek(0)
        response = HttpResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{dataset.filename}_report.pdf"'
        return response

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        })
    return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email')
    
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)
    
    user = User.objects.create_user(username=username, password=password, email=email)
    token = Token.objects.create(user=user)
    
    return Response({
        'token': token.key,
        'user': UserSerializer(user).data
    }, status=status.HTTP_201_CREATED)