"""Crop a figure from a rendered PDF page (keeps vector labels drawn over images).
usage: crop.py in.pdf page0 x0 y0 x1 y1 out.png   (coordinates in PDF points)"""
import sys,pymupdf
f,p,*r,o=sys.argv[1:]; pymupdf.open(f)[int(p)].get_pixmap(dpi=300,clip=pymupdf.Rect(*map(float,r))).save(o)
