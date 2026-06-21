from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from datetime import datetime

def generate_pdf(domain, data, filename):
    """Generate PDF report from scan results"""
    
    doc = SimpleDocTemplate(filename, pagesize=letter,
                          rightMargin=0.5*inch, leftMargin=0.5*inch,
                          topMargin=0.75*inch, bottomMargin=0.75*inch)
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#00ff41'),
        spaceAfter=30,
        alignment=1  # center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#00ff41'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    story.append(Paragraph(f"🔍 ReconX Report", title_style))
    story.append(Paragraph(f"Target: <b>{domain}</b>", styles['Normal']))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # WHOIS Section
    story.append(Paragraph("WHOIS Information", heading_style))
    whois_data = [
        ['Registrar', data['whois'].get('registrar', 'N/A')],
        ['Owner', data['whois'].get('owner', 'Privacy Protected')],
        ['Country', data['whois'].get('country', 'N/A')],
        ['Created', data['whois'].get('creation_date', 'N/A')],
        ['Expires', data['whois'].get('expiry_date', 'N/A')],
    ]
    whois_table = Table(whois_data, colWidths=[2*inch, 4*inch])
    whois_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#222222')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#00ff41')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#333333')),
    ]))
    story.append(whois_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Open Ports
    story.append(Paragraph(f"Open Ports & Services ({len(data['nmap'].get('open_ports', []))})", heading_style))
    if data['nmap'].get('open_ports'):
        ports_data = [['Port', 'Service', 'Version']]
        for port in data['nmap']['open_ports']:
            ports_data.append([
                port['port'] + '/tcp',
                port['service'],
                port['version'][:30]  # truncate long versions
            ])
        ports_table = Table(ports_data, colWidths=[1*inch, 2*inch, 3*inch])
        ports_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#00ff41')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#333333')),
        ]))
        story.append(ports_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Vulnerabilities
    story.append(Paragraph(f"Vulnerabilities ({len(data['cve'])})", heading_style))
    if data['cve']:
        cve_data = [['Severity', 'Port', 'Service', 'CVE', 'Description']]
        for v in data['cve'][:10]:  # limit to 10 for readability
            severity_color = {
                'CRITICAL': colors.red,
                'HIGH': colors.orange,
                'MEDIUM': colors.yellow,
                'LOW': colors.green
            }.get(v['severity'], colors.grey)
            
            cve_data.append([
                v['severity'],
                v['port'],
                v['service'][:15],
                v['cve'],
                v['description'][:25]
            ])
        cve_table = Table(cve_data, colWidths=[1*inch, 0.7*inch, 1.2*inch, 1.3*inch, 1.8*inch])
        cve_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#00ff41')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#333333')),
        ]))
        story.append(cve_table)
    else:
        story.append(Paragraph("No vulnerabilities found", styles['Normal']))
    story.append(Spacer(1, 0.2*inch))
    
    # Subdomains summary
    story.append(Paragraph(f"Subdomains ({len(data['merged']['subdomains'])})", heading_style))
    subdomains_text = ", ".join(sorted(data['merged']['subdomains'])[:20])
    if len(data['merged']['subdomains']) > 20:
        subdomains_text += f"... and {len(data['merged']['subdomains']) - 20} more"
    story.append(Paragraph(subdomains_text, styles['Normal']))
    story.append(Spacer(1, 0.2*inch))
    
    # DNS Records
    story.append(Paragraph("DNS Records Summary", heading_style))
    dns_summary = f"""
    IPv4 Addresses: {len(data['merged']['ipv4'])}<br/>
    IPv6 Addresses: {len(data['merged']['ipv6'])}<br/>
    Mail Servers: {len(data['merged']['mx_records'])}<br/>
    Name Servers: {len(data['merged']['ns_records'])}<br/>
    Emails Found: {len(data['merged']['emails'])}<br/>
    """
    story.append(Paragraph(dns_summary, styles['Normal']))
    
    # Build PDF
    doc.build(story)
    return filename
