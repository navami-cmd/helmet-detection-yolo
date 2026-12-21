import gradio as gr
from ultralytics import YOLO

model = YOLO("best.pt")

def detect(image, conf):
    bgr = image[:, :, ::-1]
    result = model.predict(bgr, conf=conf)[0]
    return result.plot()[:, :, ::-1]

demo = gr.Interface(
    fn=detect,
    inputs=[
        gr.Image(sources=["upload", "webcam"], type="numpy", label="Image"),
        gr.Slider(0.05, 0.9, value=0.25, label="Confidence threshold"),
    ],
    outputs=gr.Image(label="Detections"),
    title="Helmet Detection (YOLO26)",
    description="Upload an image or use your webcam to detect Helmet / No Helmet.",
)


demo.launch(share=True)
