# import numpy as np
import plotly.graph_objects as go

EDGE_COLOR = (0, 255, 0)

def init_figure(title=""):
    fig = go.Figure()

    axis_dict = {
        "showline": False,
        "showgrid": False,
        "showticklabels": False,
        "zeroline": False,
        "ticks": '',
    }

    fig.update_layout(
        title_text=title,
        xaxis=axis_dict,
        yaxis=axis_dict,
        autosize=True,
        showlegend=False,
    )

    return fig

def add_edges(fig, edges, color):
    cr, cg, cb = color
    index = 0

    for px, py, pz in edges:
        index += 1
        fig.add_trace(go.Scatter3d(x=px, y=py, z=pz, mode='lines', hoverinfo='none',
                                   name=f"t{index}", line={"color": f'rgb({cr},{cg},{cb})', "width": 2}))


def get_figure_from_edges(edges):
    fig = init_figure()
    add_edges(fig, edges, EDGE_COLOR)
    return fig

def get_figure_from_vertices(vertices):
    x = [vertex[0] for vertex in vertices]
    y = [vertex[1] for vertex in vertices]
    z = [vertex[2] for vertex in vertices]
    # nb = len(vertices)

    fig = go.Figure(data=[go.Mesh3d(x=x, y=y, z=z,
                                    hoverinfo='none',
                                    colorbar=dict(title=dict(text='vertex colors')),
                                    # https://plotly.com/python/builtin-colorscales/#discrete-color-sequences
                                    # colorscale='Jet',
                                    # Intensity of each vertex, which will be interpolated and color-coded
                                    # intensity=np.linspace(0, 1, nb, endpoint=True),
                                    alphahull=0,  # 0 for convex hull
                                    opacity=1.0,
                                    # lighting=dict(ambient=0.7, diffuse=0.5, specular=0.5, roughness=0.1),
                                    color='blue',
                                    showlegend=False,
                                    )])

    fig.update_layout(
        title_text="",
        xaxis=None,
        yaxis=None,
        autosize=True,
        showlegend=False,
    )

    return fig


def get_figure_from_vertices_and_edges(vertices, edges):
    fig = get_figure_from_vertices(vertices)
    add_edges(fig, edges, EDGE_COLOR)

    return fig
