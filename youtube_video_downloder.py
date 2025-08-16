from tkinter import *
from pytubefix import YouTube

root = Tk()
root.geometry('700x300')
root.resizable(0, 0)
root.title("YouTube 720p Downloader")
root.configure(bg='#b8f2e6')

Label(root, text='Copy the link of the video you want to download from YouTube',
      font='arial 15 bold', bg='#e4c1f9', fg='#1d3557').pack()

link = StringVar()
Label(root, text="Paste the URL here:", font="Monospace 15 bold", bg='#FFDBBB', fg="red").place(x=250, y=60)
Entry(root, width=80, textvariable=link, fg="blue", bg='#EDE8D0').place(x=92, y=90)

def Downloader():
    try:
        yt_url = str(link.get()).strip()
        yt = YouTube(yt_url)

        # Get highest quality progressive stream (video + audio together)
        video = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()

        if not video:
            Label(root, text="720p not available!", font='fancy 12', fg='red').place(x=230, y=210)
            return

        video.download()
        Label(root, text="DOWNLOADED in 720p!", font='fancy 15', fg='#22577a').place(x=200, y=210)

    except Exception as e:
        Label(root, text=f"Error: {e}", font='fancy 12', fg='#10002b').place(x=200, y=210)

Button(root, text='DOWNLOAD', font='arial 15 bold', bg='#7b2cbf', padx=2, command=Downloader).place(x=280, y=150)
root.mainloop()
