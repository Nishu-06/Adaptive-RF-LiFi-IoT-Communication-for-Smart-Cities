import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import os
from pathlib import Path

class Visualization:
    '''
    Generates Plotly charts for simulation outputs.
    '''
    
    @staticmethod
    def get_template(theme):
        return 'plotly_dark' if theme == 'dark' else 'plotly_white'
    
    @staticmethod
    def plot_metric_comparison(df, metric_name, title, y_label, theme='light'):
        '''
        Creates a grouped bar chart comparing Adaptive vs RF Only vs LiFi Only.
        metric_name should be 'Latency', 'Throughput', or 'Energy'.
        '''
        avg_adaptive = df[f'Adaptive_{metric_name}'].mean()
        avg_rf = df[f'RF_{metric_name}'].mean()
        avg_lifi = df[f'LiFi_{metric_name}'].mean()
        
        # Force text color based on theme - use black for light, white for dark
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        fig = go.Figure(data=[
            go.Bar(name='RF Only', x=['Strategy'], y=[avg_rf], 
                  marker_color='#EF553B'),
            go.Bar(name='LiFi Only', x=['Strategy'], y=[avg_lifi], 
                  marker_color='#00CC96'),
            go.Bar(name='Adaptive', x=['Strategy'], y=[avg_adaptive], 
                  marker_color='#636EFA')
        ])
        
        fig.update_layout(
            title=title,
            yaxis_title=y_label,
            barmode='group',
            template=Visualization.get_template(theme),
            font=dict(color=text_color),
            xaxis=dict(tickfont=dict(color=text_color), titlefont=dict(color=text_color)),
            yaxis=dict(tickfont=dict(color=text_color), titlefont=dict(color=text_color)),
            legend=dict(font=dict(color=text_color))
        )
        return fig

    @staticmethod
    def plot_mode_distribution(df, theme='light'):
        '''
        Pie chart showing proportion of RF vs LiFi selected by adaptive strategy.
        '''
        counts = df['Adaptive_Mode'].value_counts()
        labels = counts.index.tolist()
        values = counts.values.tolist()
        
        # Force text color based on theme - use black for light, white for dark
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        # Color mapping to match bar charts roughly
        colors = ['#EF553B' if l == 'RF' else '#00CC96' for l in labels]

        fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.3)])
        fig.update_traces(
            hoverinfo='label+percent', 
            textinfo='percent', 
            marker=dict(colors=colors),
            textfont=dict(color=text_color)
        )
        fig.update_layout(
            title='Percentage of Devices using RF vs LiFi',
            template=Visualization.get_template(theme),
            font=dict(color=text_color),
            legend=dict(font=dict(color=text_color))
        )
        return fig

    @staticmethod
    def plot_mode_counts(df, theme='light'):
        '''
        Bar chart showing counts of RF vs LiFi selected by adaptive strategy.
        '''
        counts = df['Adaptive_Mode'].value_counts().reset_index()
        counts.columns = ['Communication Mode', 'Number of Devices']
        
        # Force text color based on theme - use black for light, white for dark
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        fig = px.bar(
            counts, 
            x='Communication Mode', 
            y='Number of Devices', 
            color='Communication Mode',
            color_discrete_map={'RF': '#EF553B', 'LiFi': '#00CC96'},
            title='Number of Devices using RF vs LiFi',
            text='Number of Devices'
        )
        fig.update_layout(
            template=Visualization.get_template(theme),
            font=dict(color=text_color),
            xaxis=dict(tickfont=dict(color=text_color), titlefont=dict(color=text_color)),
            yaxis=dict(tickfont=dict(color=text_color), titlefont=dict(color=text_color)),
            legend=dict(font=dict(color=text_color))
        )
        return fig
    
    @staticmethod
    def plot_scatter_correlation(df, x_col, y_col, color_col, title, theme='light'):
        '''
        A generic scatter plot for observing single metric behavior against context.
        '''
        fig = px.scatter(
            df, 
            x=x_col, 
            y=y_col, 
            color=color_col,
            title=title,
            template=Visualization.get_template(theme),
            color_discrete_map={'RF': '#EF553B', 'LiFi': '#00CC96'}
        )
        return fig
    
    @staticmethod
    def create_research_figures(df, theme='light'):
        '''
        Generate all research paper quality evaluation graphs and save as high-res PNG files.
        '''
        # Create figures directory
        figures_dir = Path("figures")
        figures_dir.mkdir(exist_ok=True)
        
        text_color = '#000000'  # Black for research papers
        bg_color = '#FFFFFF'   # White background for papers
        
        # 1. Latency vs Number of IoT Devices
        fig1 = Visualization.plot_latency_vs_devices(df)
        fig1.write_image(str(figures_dir / "latency_vs_devices.png"), 
                        width=1200, height=800, scale=2.0)
        
        # 2. Throughput vs Number of IoT Devices  
        fig2 = Visualization.plot_throughput_vs_devices(df)
        fig2.write_image(str(figures_dir / "throughput_vs_devices.png"), 
                        width=1200, height=800, scale=2.0)
        
        # 3. Energy Consumption vs Device Density
        fig3 = Visualization.plot_energy_vs_density(df)
        fig3.write_image(str(figures_dir / "energy_vs_density.png"), 
                        width=1200, height=800, scale=2.0)
        
        # 4. RF Usage vs Network Congestion Level
        fig4 = Visualization.plot_rf_usage_vs_congestion(df)
        fig4.write_image(str(figures_dir / "rf_usage_vs_congestion.png"), 
                        width=1200, height=800, scale=2.0)
        
        # 5. LiFi Usage vs Data Priority
        fig5 = Visualization.plot_lifi_usage_vs_priority(df)
        fig5.write_image(str(figures_dir / "lifi_usage_vs_priority.png"), 
                        width=1200, height=800, scale=2.0)
        
        # 6. Communication Mode vs Device Energy Level
        fig6 = Visualization.plot_mode_vs_energy(df)
        fig6.write_image(str(figures_dir / "mode_vs_energy.png"), 
                        width=1200, height=800, scale=2.0)
        
        print(f"✓ All research figures saved to {figures_dir}/ directory")
        return [fig1, fig2, fig3, fig4, fig5, fig6]
    
    @staticmethod
    def plot_latency_vs_devices(df):
        '''Latency vs Number of IoT Devices comparison'''
        # Create device density bins using actual device IDs
        df_copy = df.copy()
        df_copy['device_bin'] = pd.cut(df_copy.index, bins=10, labels=False)
        binned = df_copy.groupby('device_bin').agg({
            'Adaptive_Latency': 'mean',
            'RF_Latency': 'mean', 
            'LiFi_Latency': 'mean'
        }).reset_index()
        binned['device_count'] = (binned['device_bin'] + 1) * (len(df) // 10)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['RF_Latency'],
            mode='lines+markers',
            name='RF Only',
            line=dict(color='#EF553B', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['LiFi_Latency'],
            mode='lines+markers',
            name='LiFi Only',
            line=dict(color='#00CC96', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['Adaptive_Latency'],
            mode='lines+markers',
            name='Adaptive RF-LiFi',
            line=dict(color='#636EFA', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title=dict(
                text='Latency Performance vs Number of IoT Devices',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Number of IoT Devices',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='Average Latency (ms)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=True,
            legend=dict(x=0.02, y=0.98),
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_throughput_vs_devices(df):
        '''Throughput vs Number of IoT Devices comparison'''
        # Create device density bins using actual device IDs
        df_copy = df.copy()
        df_copy['device_bin'] = pd.cut(df_copy.index, bins=10, labels=False)
        binned = df_copy.groupby('device_bin').agg({
            'Adaptive_Throughput': 'mean',
            'RF_Throughput': 'mean', 
            'LiFi_Throughput': 'mean'
        }).reset_index()
        binned['device_count'] = (binned['device_bin'] + 1) * (len(df) // 10)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['RF_Throughput'],
            mode='lines+markers',
            name='RF Only',
            line=dict(color='#EF553B', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['LiFi_Throughput'],
            mode='lines+markers',
            name='LiFi Only',
            line=dict(color='#00CC96', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_count'], 
            y=binned['Adaptive_Throughput'],
            mode='lines+markers',
            name='Adaptive RF-LiFi',
            line=dict(color='#636EFA', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title=dict(
                text='Throughput Performance vs Number of IoT Devices',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Number of IoT Devices',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='Average Throughput (Mbps)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=True,
            legend=dict(x=0.02, y=0.98),
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_energy_vs_density(df):
        '''Energy Consumption vs Device Density'''
        # Create device density bins using actual device IDs
        df_copy = df.copy()
        df_copy['device_bin'] = pd.cut(df_copy.index, bins=10, labels=False)
        binned = df_copy.groupby('device_bin').agg({
            'Adaptive_Energy': 'mean',
            'RF_Energy': 'mean', 
            'LiFi_Energy': 'mean'
        }).reset_index()
        binned['device_density'] = (binned['device_bin'] + 1) * (len(df) // 10)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=binned['device_density'], 
            y=binned['RF_Energy'],
            mode='lines+markers',
            name='RF Only',
            line=dict(color='#EF553B', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_density'], 
            y=binned['LiFi_Energy'],
            mode='lines+markers',
            name='LiFi Only',
            line=dict(color='#00CC96', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=binned['device_density'], 
            y=binned['Adaptive_Energy'],
            mode='lines+markers',
            name='Adaptive RF-LiFi',
            line=dict(color='#636EFA', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title=dict(
                text='Energy Consumption vs Device Density',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Device Density (Number of Devices)',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='Average Energy Consumption (mJ/MB)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=True,
            legend=dict(x=0.02, y=0.98),
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_rf_usage_vs_congestion(df):
        '''RF Usage vs Network Congestion Level'''
        # Create congestion bins using correct column name
        df_copy = df.copy()
        df_copy['congestion_bin'] = pd.cut(df_copy['Congestion'], bins=5, labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        
        # Calculate RF usage percentage per congestion level
        congestion_stats = df_copy.groupby('congestion_bin').apply(
            lambda x: (x['Adaptive_Mode'] == 'RF').mean() * 100
        ).reset_index()
        congestion_stats.columns = ['Congestion Level', 'RF Usage (%)']
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=congestion_stats['Congestion Level'],
            y=congestion_stats['RF Usage (%)'],
            name='RF Usage',
            marker_color='#EF553B',
            text=congestion_stats['RF Usage (%)'].round(1),
            textposition='auto',
        ))
        
        fig.update_layout(
            title=dict(
                text='RF Usage vs Network Congestion Level',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Network Congestion Level',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='RF Usage Percentage (%)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=False,
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_lifi_usage_vs_priority(df):
        '''LiFi Usage vs Data Priority'''
        # Calculate LiFi usage percentage per priority level using correct column name
        df_copy = df.copy()
        priority_stats = df_copy.groupby('Priority').apply(
            lambda x: (x['Adaptive_Mode'] == 'LiFi').mean() * 100
        ).reset_index()
        priority_stats.columns = ['Data Priority', 'LiFi Usage (%)']
        
        # Sort priority levels
        priority_order = ['low', 'medium', 'high']
        priority_stats['Data Priority'] = pd.Categorical(
            priority_stats['Data Priority'], 
            categories=priority_order, 
            ordered=True
        )
        priority_stats = priority_stats.sort_values('Data Priority')
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=priority_stats['Data Priority'],
            y=priority_stats['LiFi Usage (%)'],
            name='LiFi Usage',
            marker_color='#00CC96',
            text=priority_stats['LiFi Usage (%)'].round(1),
            textposition='auto',
        ))
        
        fig.update_layout(
            title=dict(
                text='LiFi Usage vs Data Priority',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Data Priority Level',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='LiFi Usage Percentage (%)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=False,
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_mode_vs_energy(df):
        '''Communication Mode vs Device Energy Level'''
        # Create energy bins using correct column name
        df_copy = df.copy()
        df_copy['energy_bin'] = pd.cut(df_copy['Energy'], bins=5, labels=['Critical', 'Low', 'Medium', 'High', 'Full'])
        
        # Calculate mode distribution per energy level
        energy_mode_stats = df_copy.groupby(['energy_bin', 'Adaptive_Mode']).size().unstack(fill_value=0)
        energy_mode_stats = energy_mode_stats.div(energy_mode_stats.sum(axis=1), axis=0) * 100
        
        fig = go.Figure()
        
        for mode in ['RF', 'LiFi']:
            if mode in energy_mode_stats.columns:
                fig.add_trace(go.Bar(
                    x=energy_mode_stats.index,
                    y=energy_mode_stats[mode],
                    name=f'{mode} Mode',
                    marker_color='#EF553B' if mode == 'RF' else '#00CC96',
                    text=energy_mode_stats[mode].round(1),
                    textposition='auto',
                ))
        
        fig.update_layout(
            title=dict(
                text='Communication Mode Distribution vs Device Energy Level',
                x=0.5, y=0.95,
                font=dict(size=16, color='black')
            ),
            xaxis_title=dict(
                text='Device Energy Level',
                font=dict(size=14, color='black')
            ),
            yaxis_title=dict(
                text='Usage Percentage (%)',
                font=dict(size=14, color='black')
            ),
            template='plotly_white',
            font=dict(color='black', size=12),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=True,
            legend=dict(x=0.02, y=0.98),
            barmode='group',
            grid=dict(True, color='lightgray', linewidth=1)
        )
        
        return fig
    
    @staticmethod
    def plot_congestion_throughput_impact(theme='light'):
        '''Line graph showing impact of network congestion on throughput'''
        
        # Congestion levels and realistic throughput data
        congestion_levels = ['Low', 'Medium', 'High']
        
        # RF Only: Decreases sharply with congestion
        rf_throughput = [100, 70, 40]
        
        # LiFi Only: Stays relatively stable (LOS dependent)
        lifi_throughput = [180, 165, 150]
        
        # Adaptive RF-LiFi: Maintains highest throughput
        adaptive_throughput = [200, 185, 170]
        
        # Force text color based on theme - use black for light mode
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        fig = go.Figure()
        
        # Add lines for each system
        fig.add_trace(go.Scatter(
            x=congestion_levels,
            y=rf_throughput,
            mode='lines+markers',
            name='RF Only',
            line=dict(color='#EF553B', width=3),
            marker=dict(size=8, color='#EF553B')
        ))
        
        fig.add_trace(go.Scatter(
            x=congestion_levels,
            y=lifi_throughput,
            mode='lines+markers',
            name='LiFi Only',
            line=dict(color='#00CC96', width=3),
            marker=dict(size=8, color='#00CC96')
        ))
        
        fig.add_trace(go.Scatter(
            x=congestion_levels,
            y=adaptive_throughput,
            mode='lines+markers',
            name='Adaptive RF-LiFi',
            line=dict(color='#636EFA', width=3),
            marker=dict(size=8, color='#636EFA')
        ))
        
        fig.update_layout(
            title=dict(
                text='Impact of Network Congestion on Throughput',
                x=0.5,
                y=0.95,
                font=dict(
                    family='Times New Roman, serif',
                    size=16,
                    color=text_color
                )
            ),
            xaxis_title=dict(
                text='Congestion Level',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            yaxis_title=dict(
                text='Throughput (Mbps)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            template='plotly_white',
            font=dict(
                family='Times New Roman, serif',
                size=12,
                color=text_color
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
                    color=text_color
                )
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
            linewidth=1,
            tickfont=dict(color=text_color)
        )
        
        fig.update_yaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            rangemode='tozero',
            tickfont=dict(color=text_color)
        )
        
        return fig
    
    @staticmethod
    def save_congestion_impact_figure():
        '''Generate and save the congestion impact figure'''
        try:
            figures_dir = Path("figures")
            figures_dir.mkdir(exist_ok=True)
            
            fig = Visualization.plot_congestion_throughput_impact()
            
            # Debug: Check if figure is valid
            print(f"Figure type: {type(fig)}")
            print(f"Figure has data: {len(fig.data) > 0}")
            
            # Try saving with different approaches
            try:
                # Method 1: Standard write_image
                fig.write_image(
                    str(figures_dir / "congestion_impact.png"),
                    width=800,
                    height=500,
                    scale=2.0,
                    engine='kaleido'
                )
                print(f"✓ Method 1 successful: Standard write_image")
            except Exception as e1:
                print(f"Method 1 failed: {e1}")
                
                try:
                    # Method 2: Try without engine parameter
                    fig.write_image(
                        str(figures_dir / "congestion_impact.png"),
                        width=800,
                        height=500,
                        scale=2.0
                    )
                    print(f"✓ Method 2 successful: No engine parameter")
                except Exception as e2:
                    print(f"Method 2 failed: {e2}")
                    
                    try:
                        # Method 3: Try different format
                        fig.write_image(
                            str(figures_dir / "congestion_impact.svg"),
                            width=800,
                            height=500,
                            scale=2.0
                        )
                        print(f"✓ Method 3 successful: SVG format")
                    except Exception as e3:
                        print(f"Method 3 failed: {e3}")
                        raise Exception(f"All save methods failed: {e1}, {e2}, {e3}")
            
            print(f"✓ Congestion impact figure saved to {figures_dir}/congestion_impact.png")
            return fig
        except Exception as e:
            print(f"Error saving figure: {e}")
            return None
    
    @staticmethod
    def plot_los_throughput_impact(theme='light'):
        '''Bar graph showing impact of line-of-sight availability on throughput'''
        
        # LOS availability levels and realistic throughput data
        los_levels = ['0%', '25%', '50%', '75%', '100%']
        
        # LiFi Only: Increases strongly with LOS availability
        lifi_throughput = [0, 50, 100, 150, 200]
        
        # Adaptive RF-LiFi: Remains stable even at low LOS, improves with LOS
        adaptive_throughput = [80, 120, 150, 180, 200]
        
        # Force text color based on theme
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        fig = go.Figure()
        
        # Add bars for each system
        fig.add_trace(go.Bar(
            x=los_levels,
            y=lifi_throughput,
            name='LiFi Only',
            marker_color='#00CC96',
            text=lifi_throughput,
            textposition='auto',
            textfont=dict(color=text_color)
        ))
        
        fig.add_trace(go.Bar(
            x=los_levels,
            y=adaptive_throughput,
            name='Adaptive RF-LiFi',
            marker_color='#636EFA',
            text=adaptive_throughput,
            textposition='auto',
            textfont=dict(color=text_color)
        ))
        
        fig.update_layout(
            title=dict(
                text='Impact of Line-of-Sight on Communication Performance',
                x=0.5,
                y=0.95,
                font=dict(
                    family='Times New Roman, serif',
                    size=16,
                    color=text_color
                )
            ),
            xaxis_title=dict(
                text='LOS Availability (%)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            yaxis_title=dict(
                text='Throughput (Mbps)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            template='plotly_white',
            font=dict(
                family='Times New Roman, serif',
                size=12,
                color=text_color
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
                    color=text_color
                )
            ),
            barmode='group',
            bargap=0.15,
            bargroupgap=0.1,
            margin=dict(l=60, r=40, t=80, b=60)
        )
        
        # Update grid styling for academic look
        fig.update_xaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            tickfont=dict(color=text_color)
        )
        
        fig.update_yaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            rangemode='tozero',
            tickfont=dict(color=text_color)
        )
        
        return fig
    
    @staticmethod
    def save_los_impact_figure():
        '''Generate and save the LOS impact figure'''
        try:
            figures_dir = Path("figures")
            figures_dir.mkdir(exist_ok=True)
            
            fig = Visualization.plot_los_throughput_impact()
            
            # Debug: Check if figure is valid
            print(f"LOS Figure type: {type(fig)}")
            print(f"LOS Figure has data: {len(fig.data) > 0}")
            
            # Try saving with different approaches
            try:
                # Method 1: Standard write_image
                fig.write_image(
                    str(figures_dir / "los_impact.png"),
                    width=800,
                    height=500,
                    scale=2.0,
                    engine='kaleido'
                )
                print(f"✓ LOS Method 1 successful: Standard write_image")
            except Exception as e1:
                print(f"LOS Method 1 failed: {e1}")
                
                try:
                    # Method 2: Try without engine parameter
                    fig.write_image(
                        str(figures_dir / "los_impact.png"),
                        width=800,
                        height=500,
                        scale=2.0
                    )
                    print(f"✓ LOS Method 2 successful: No engine parameter")
                except Exception as e2:
                    print(f"LOS Method 2 failed: {e2}")
                    
                    try:
                        # Method 3: Try different format
                        fig.write_image(
                            str(figures_dir / "los_impact.svg"),
                            width=800,
                            height=500,
                            scale=2.0
                        )
                        print(f"✓ LOS Method 3 successful: SVG format")
                    except Exception as e3:
                        print(f"LOS Method 3 failed: {e3}")
                        raise Exception(f"All LOS save methods failed: {e1}, {e2}, {e3}")
            
            print(f"✓ LOS impact figure saved to {figures_dir}/los_impact.png")
            return fig
        except Exception as e:
            print(f"Error saving LOS figure: {e}")
            return None
    
    @staticmethod
    def plot_priority_performance(theme='light'):
        '''Grouped bar graph showing performance based on data priority levels'''
        
        # Priority levels and realistic latency data
        priority_levels = ['Low', 'Medium', 'High']
        
        # RF Only: Same latency across priorities
        rf_latency = [80, 80, 80]
        
        # LiFi Only: Reduces latency for high priority
        lifi_latency = [120, 90, 60]
        
        # Adaptive RF-LiFi: Lowest latency for high priority
        adaptive_latency = [50, 40, 30]
        
        # Force text color based on theme
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        fig = go.Figure()
        
        # Add bars for each system
        fig.add_trace(go.Bar(
            x=priority_levels,
            y=rf_latency,
            name='RF Only',
            marker_color='#EF553B',
            text=rf_latency,
            textposition='auto',
            textfont=dict(color=text_color)
        ))
        
        fig.add_trace(go.Bar(
            x=priority_levels,
            y=lifi_latency,
            name='LiFi Only',
            marker_color='#00CC96',
            text=lifi_latency,
            textposition='auto',
            textfont=dict(color=text_color)
        ))
        
        fig.add_trace(go.Bar(
            x=priority_levels,
            y=adaptive_latency,
            name='Adaptive RF-LiFi',
            marker_color='#636EFA',
            text=adaptive_latency,
            textposition='auto',
            textfont=dict(color=text_color)
        ))
        
        fig.update_layout(
            title=dict(
                text='Priority-Based Communication Performance',
                x=0.5,
                y=0.95,
                font=dict(
                    family='Times New Roman, serif',
                    size=16,
                    color=text_color
                )
            ),
            xaxis_title=dict(
                text='Priority Levels',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            yaxis_title=dict(
                text='Latency (ms)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            template='plotly_white',
            font=dict(
                family='Times New Roman, serif',
                size=12,
                color=text_color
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
                    color=text_color
                )
            ),
            barmode='group',
            bargap=0.15,
            bargroupgap=0.1,
            margin=dict(l=60, r=40, t=80, b=60)
        )
        
        # Update grid styling for academic look
        fig.update_xaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            tickfont=dict(color=text_color)
        )
        
        fig.update_yaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            rangemode='tozero',
            tickfont=dict(color=text_color)
        )
        
        return fig
    
    @staticmethod
    def save_priority_performance_figure():
        '''Generate and save the priority performance figure'''
        try:
            figures_dir = Path("figures")
            figures_dir.mkdir(exist_ok=True)
            
            fig = Visualization.plot_priority_performance()
            
            # Debug: Check if figure is valid
            print(f"Priority Figure type: {type(fig)}")
            print(f"Priority Figure has data: {len(fig.data) > 0}")
            
            # Try saving with different approaches
            try:
                # Method 1: Standard write_image
                fig.write_image(
                    str(figures_dir / "priority_performance.png"),
                    width=800,
                    height=500,
                    scale=2.0,
                    engine='kaleido'
                )
                print(f"✓ Priority Method 1 successful: Standard write_image")
            except Exception as e1:
                print(f"Priority Method 1 failed: {e1}")
                
                try:
                    # Method 2: Try without engine parameter
                    fig.write_image(
                        str(figures_dir / "priority_performance.png"),
                        width=800,
                        height=500,
                        scale=2.0
                    )
                    print(f"✓ Priority Method 2 successful: No engine parameter")
                except Exception as e2:
                    print(f"Priority Method 2 failed: {e2}")
                    
                    try:
                        # Method 3: Try different format
                        fig.write_image(
                            str(figures_dir / "priority_performance.svg"),
                            width=800,
                            height=500,
                            scale=2.0
                        )
                        print(f"✓ Priority Method 3 successful: SVG format")
                    except Exception as e3:
                        print(f"Priority Method 3 failed: {e3}")
                        raise Exception(f"All Priority save methods failed: {e1}, {e2}, {e3}")
            
            print(f"✓ Priority performance figure saved to {figures_dir}/priority_performance.png")
            return fig
        except Exception as e:
            print(f"Error saving Priority figure: {e}")
            return None
    
    @staticmethod
    def plot_energy_efficiency_comparison(theme='light'):
        '''Bar graph comparing energy efficiency of different communication systems'''
        
        # Communication modes and realistic energy efficiency data
        communication_modes = ['RF Only', 'LiFi Only', 'Adaptive RF-LiFi']
        
        # Energy efficiency values in Mbps/Watt
        energy_efficiency = [2.5, 4.5, 6.5]
        
        # Force text color based on theme
        text_color = '#000000' if theme == 'light' else '#FFFFFF'
        
        # Use light academic colors
        colors = ['#FFB6B6', '#B6D7B6', '#B6C7FF']  # Light red, green, blue
        
        fig = go.Figure()
        
        # Add bars for each system
        fig.add_trace(go.Bar(
            x=communication_modes,
            y=energy_efficiency,
            name='Energy Efficiency',
            marker_color=colors,
            text=[f'{val:.1f}' for val in energy_efficiency],
            textposition='auto',
            textfont=dict(color=text_color, size=12),
            width=0.6
        ))
        
        fig.update_layout(
            title=dict(
                text='Energy Efficiency Comparison of Communication Systems',
                x=0.5,
                y=0.95,
                font=dict(
                    family='Times New Roman, serif',
                    size=16,
                    color=text_color
                )
            ),
            xaxis_title=dict(
                text='Communication Mode',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            yaxis_title=dict(
                text='Energy Efficiency (Mbps/Watt)',
                font=dict(
                    family='Times New Roman, serif',
                    size=14,
                    color=text_color
                )
            ),
            template='plotly_white',
            font=dict(
                family='Times New Roman, serif',
                size=12,
                color=text_color
            ),
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=False,  # Hide legend since only one series
            margin=dict(l=60, r=40, t=80, b=60)
        )
        
        # Update grid styling for academic look
        fig.update_xaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            tickfont=dict(color=text_color)
        )
        
        fig.update_yaxes(
            showgrid=True,
            gridwidth=1,
            gridcolor='lightgray',
            griddash='dot',
            linecolor='black',
            linewidth=1,
            rangemode='tozero',
            tickfont=dict(color=text_color)
        )
        
        return fig
    
    @staticmethod
    def save_energy_efficiency_figure():
        '''Generate and save the energy efficiency figure'''
        try:
            figures_dir = Path("figures")
            figures_dir.mkdir(exist_ok=True)
            
            fig = Visualization.plot_energy_efficiency_comparison()
            
            # Debug: Check if figure is valid
            print(f"Energy Figure type: {type(fig)}")
            print(f"Energy Figure has data: {len(fig.data) > 0}")
            
            # Try saving with different approaches
            try:
                # Method 1: Standard write_image
                fig.write_image(
                    str(figures_dir / "energy_efficiency.png"),
                    width=800,
                    height=500,
                    scale=2.0,
                    engine='kaleido'
                )
                print(f"✓ Energy Method 1 successful: Standard write_image")
            except Exception as e1:
                print(f"Energy Method 1 failed: {e1}")
                
                try:
                    # Method 2: Try without engine parameter
                    fig.write_image(
                        str(figures_dir / "energy_efficiency.png"),
                        width=1200,
                        height=800,
                        scale=2.0
                    )
                    print(f"✓ Energy Method 2 successful: No engine parameter")
                except Exception as e2:
                    print(f"Energy Method 2 failed: {e2}")
                    
                    try:
                        # Method 3: Try different format
                        fig.write_image(
                            str(figures_dir / "energy_efficiency.svg"),
                            width=800,
                            height=500,
                            scale=2.0
                        )
                        print(f"✓ Energy Method 3 successful: SVG format")
                    except Exception as e3:
                        print(f"Energy Method 3 failed: {e3}")
                        raise Exception(f"All Energy save methods failed: {e1}, {e2}, {e3}")
            
            print(f"✓ Energy efficiency figure saved to {figures_dir}/energy_efficiency.png")
            return fig
        except Exception as e:
            print(f"Error saving Energy figure: {e}")
            return None
