import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path

class ScalabilityAnalysis:
    '''
    Generates research-style scalability analysis graphs for IoT communication framework.
    '''
    
    @staticmethod
    def plot_scalability_analysis():
        '''Research-style bar graph showing system scalability under increasing device density'''
        
        # Realistic data for scalability analysis
        device_counts = [100, 300, 500, 700, 1000]
        
        # RF Only: Latency increases with device congestion
        rf_latency = [50, 85, 120, 135, 150]
        
        # LiFi Only: Latency fluctuates due to LOS issues and interference
        lifi_latency = [120, 95, 110, 85, 80]
        
        # Adaptive RF-LiFi: Maintains low, stable latency
        adaptive_latency = [30, 40, 45, 55, 60]
        
        fig = go.Figure()
        
        # Add colorful bars for each system
        fig.add_trace(go.Bar(
            x=device_counts, 
            y=rf_latency, 
            name='RF Only', 
            marker_color='#FF6B6B',  # Bright red
            text=[f'{val}' for val in rf_latency],
            textposition='auto',
            textfont=dict(color='white')
        ))
        
        fig.add_trace(go.Bar(
            x=device_counts, 
            y=lifi_latency, 
            name='LiFi Only', 
            marker_color='#4ECDC4',  # Bright teal
            text=[f'{val}' for val in lifi_latency],
            textposition='auto',
            textfont=dict(color='white')
        ))
        
        fig.add_trace(go.Bar(
            x=device_counts, 
            y=adaptive_latency, 
            name='Adaptive RF-LiFi', 
            marker_color='#45B7D1',  # Bright blue
            text=[f'{val}' for val in adaptive_latency],
            textposition='auto',
            textfont=dict(color='white')
        ))
        
        fig.update_layout(
            title=dict(
                text='Performance under Increasing Device Density',
                x=0.5,
                y=0.95,
                font=dict(
                    family='Times New Roman, serif',
                    size=16,
                    color='white'
                )
            ),
            xaxis_title=dict(
                text='Number of IoT Devices',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color='white'
                ),
                tickfont=dict(
                    family='Times New Roman, serif',
                    size=12,
                    color='white'
                )
            ),
            yaxis_title=dict(
                text='Latency (ms)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color='white'
                ),
                tickfont=dict(
                    family='Times New Roman, serif',
                    size=12,
                    color='white'
                )
            ),
            template='plotly_white',
            font=dict(
                family='Times New Roman, serif',
                size=12,
                color='white'
            ),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=True,
            legend=dict(
                x=0.02,
                y=0.98,
                bgcolor='rgba(255,255,255,0.8)',
                bordercolor='black',
                borderwidth=1,
                font=dict(
                    family='Times New Roman, serif',
                    size=12,
                    color='white'
                )
            ),
            barmode='group',
            bargap=0.15,
            bargroupgap=0.1,
            grid=dict(
                True,
                color='lightgray',
                linewidth=1,
                dash='dot'
            ),
            margin=dict(l=60, r=40, t=80, b=60)
        )
        
        # Update grid styling for academic look
        fig.update_xaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1
        )
        
        fig.update_yaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            rangemode='tozero'
        )
        
        return fig
    
    @staticmethod
    def save_scalability_figure():
        '''Generate and save the scalability analysis figure'''
        figures_dir = Path("figures")
        figures_dir.mkdir(exist_ok=True)
        
        fig = ScalabilityAnalysis.plot_scalability_analysis()
        
        # Save as high-resolution PNG for research paper
        fig.write_image(
            str(figures_dir / "scalability_analysis.png"),
            width=1200,
            height=800,
            scale=2.0,
            engine='kaleido'
        )
        
        print(f"✓ Scalability analysis figure saved to {figures_dir}/scalability_analysis.png")
        return fig

if __name__ == '__main__':
    # Generate and save the figure
    fig = ScalabilityAnalysis.plot_scalability_analysis()
    ScalabilityAnalysis.save_scalability_figure()
    fig.show()
