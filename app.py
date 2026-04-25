import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")

    #image portion
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files = True
    )
    
    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader('Uploaded image')

            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)


    #difficulty
    select_opt = st.selectbox(
        "Enter the difficulty of your quiz",
        ["Easy", "Medium", "Hard"],
        index=None
    )

    pressed = st.button("Click the button to initiate AI", type="primary")

if pressed:
    if not images:
        st.error("You must Upload one Image")
    if not select_opt:
        st.error("You must select a difficulty")

    if images and select_opt:

        #note 
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("AI is writting for you..."):

                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)


        #audio transcip
        with st.container(border=True):
            st.subheader("Audio Transcription")

            #the portion below will be replaced by API call
            with st.spinner("AI is try to specking for you..."):
                 
                #clearing markdown
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("'","")


                audio_transcripte = audio_transcription(generated_notes)
                st.audio(audio_transcripte)


        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({select_opt} Level)")
            with st.spinner("AI making Quiz for you..."):
                quizzes = quiz_generator(pil_images, select_opt)
                st.markdown(quizzes)
