import streamlit as st
import matplotlib.pyplot as plt
import colorsys
import math
import imageio

st.title("무지개 터틀 애니메이션 🐢🌈")

# 애니메이션 생성 함수
def make_animation():
    frames = []
    h = 0
    angle = 0

    x, y = 0, 0
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_facecolor("black")
    ax.axis("off")

    for i in range(16):
        for j in range(18):
            c = colorsys.hsv_to_rgb(h, 1, 1)
            h += 0.005
            radius = 150 - j * 6

            theta = math.radians(angle)
            x += radius * math.cos(theta)
            y += radius * math.sin(theta)
            ax.plot(x, y, "o", color=c, markersize=2)

            angle += 90

            # 프레임 저장
            fig.canvas.draw()
            image = np.frombuffer(fig.canvas.tostring_rgb(), dtype='uint8')
            image = image.reshape(fig.canvas.get_width_height()[::-1] + (3,))
            frames.append(image.copy())

    imageio.mimsave("turtle.gif", frames, fps=20)

if st.button("애니메이션 만들기"):
    import numpy as np
    make_animation()
    st.image("turtle.gif")
    st.success("완료! 이제 애니메이션을 볼 수 있어요 🎉")
