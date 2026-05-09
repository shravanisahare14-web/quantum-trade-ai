import plotly.graph_objects as go


def create_chart(df, ticker):

    fig = go.Figure()

    # -----------------------------------
    # CANDLESTICK CHART
    # -----------------------------------

    fig.add_trace(

        go.Candlestick(

            x=df.index,

            open=df['Open'],

            high=df['High'],

            low=df['Low'],

            close=df['Close'],

            name='Candlestick',

            increasing=dict(

                line=dict(
                    color='#22C55E',
                    width=2
                ),

                fillcolor='#22C55E'
            ),

            decreasing=dict(

                line=dict(
                    color='#EF4444',
                    width=2
                ),

                fillcolor='#EF4444'
            )
        )
    )

    # -----------------------------------
    # MA20
    # -----------------------------------

    fig.add_trace(

        go.Scatter(

            x=df.index,

            y=df['MA20'],

            line=dict(

                color='#22D3EE',

                width=2
            ),

            opacity=0.85,

            name='MA20'
        )
    )

    # -----------------------------------
    # MA50
    # -----------------------------------

    fig.add_trace(

        go.Scatter(

            x=df.index,

            y=df['MA50'],

            line=dict(

                color='#8B5CF6',

                width=2
            ),

            opacity=0.85,

            name='MA50'
        )
    )

    # -----------------------------------
    # LAYOUT
    # -----------------------------------

    fig.update_layout(

        template='plotly_dark',

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color='white'
        ),

        height=700,

        margin=dict(
            l=10,
            r=10,
            t=60,
            b=10
        ),

        xaxis_rangeslider_visible=False,

        title=dict(

            text=f'{ticker} Market Intelligence',

            font=dict(

                size=28,

                family='Orbitron'
            )
        ),

        legend=dict(

            orientation='h',

            yanchor='bottom',

            y=1.02,

            xanchor='right',

            x=1
        )
    )

    # -----------------------------------
    # GRID STYLING
    # -----------------------------------

    fig.update_xaxes(

        showgrid=False
    )

    fig.update_yaxes(

        gridcolor='rgba(255,255,255,0.08)'
    )

    return fig