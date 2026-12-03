#Show images

import sys

import base64
from io import BytesIO

# Module with functions to get information about objects:
from glob import glob
#Modify the path to a directory on your machine
import os
import glob

# Astropy tools:
from astropy.io import ascii, fits
from astropy.utils.data import download_file
from astropy.visualization import ImageNormalize, ManualInterval, LogStretch, LinearStretch


import matplotlib.pyplot as plt
import matplotlib as mpl


mpl.rcParams['savefig.dpi'] = 80
mpl.rcParams['figure.dpi'] = 80


# Individual steps that make up calwebb_image3
from jwst import datamodels


output_dir=sys.argv[1]
print(output_dir, '********output_dir*******')


# image_file = glob.glob("jw*-o*_i2d.fits")[0]
# print(image_file)

image_file = []

for file in glob.glob("jw*-o*_i2d.fits"):
    image_file.append(file)

image_file.sort()

print(image_file)


source_cf = []

for file in glob.glob("jw*-o*_cat.ecsv"):
    source_cf.append(file)

source_cf.sort()

print(source_cf)


segmentation_mf = []

for file in glob.glob("jw*-o*_segm.fits"):
    segmentation_mf.append(file)

segmentation_mf.sort()

print(segmentation_mf)


dct={}
lengtho=len(image_file)

if len(segmentation_mf) == 0 or len(source_cf) == 0:
    imageonly=1
    for i in range(lengtho):
        segmentation_mf.append('empty')
        source_cf.append('empty')
else:
    imageonly=0

    
for i in range(lengtho):
 dct[i]=[image_file[i], segmentation_mf[i], source_cf[i]]

def fd(dct):
    for i in dct:
        print(dct[i])
        for j in dct[i]:
           print(j)

fd(dct)

imf=''
sef=''
caf=''

def image_files(dct):
    for i in dct:
        imf=dct[i][0]
        sef=dct[i][1]
        caf=dct[i][2]
        print('*****',imf)
        print('*****',sef)
        print('*****',caf)
        mosaic_file = os.path.join(output_dir, imf)
        mosaic = datamodels.open(mosaic_file)
        show_image(mosaic.data, vmin=0, vmax=5, ifile=imf)
        if not imageonly:
            segmentation_map_file = os.path.join(output_dir, sef)
            seg_map = fits.getdata(segmentation_map_file)
            show_image(seg_map, vmin=0, vmax=5, scale='linear', ifile=sef, typ="Segmentation")
            source_cat_file = os.path.join(output_dir, caf)
            source_cat = ascii.read(source_cat_file)
            #print(source_cat)
            overlay_catalog(mosaic.data, source_cat, flux_limit=5e-7, vmin=0, vmax=10,
                title='Final mosaic with source catalog', ifile=caf, typ="Catalog")



def show_image(data_2d, vmin, vmax, xpixel=None, ypixel=None, title=None,
               scale='log', units='MJy/str', ifile='', typ=''):
    """Function to generate a 2D, log-scaled image of the data, 
    with an option to highlight a specific pixel.
    
    data_2d : numpy.ndarray
        2D image to be displayed
        
    vmin : float
        Minimum signal value to use for scaling
        
    vmax : float
        Maximum signal value to use for scaling
        
    xpixel : int
        X-coordinate of pixel to highlight
        
    ypixel : int
        Y-coordinate of pixel to highlight
        
    title : str
        String to use for the plot title
        
    scale : str
        Specify scaling of the image. Can be 'log' or 'linear'
        
    units : str
        Units of the data. Used for the annotation in the
        color bar
    """
    if scale == 'log':
        norm = ImageNormalize(data_2d, interval=ManualInterval(vmin=vmin, vmax=vmax),
                              stretch=LogStretch())
    elif scale == 'linear':
        norm = ImageNormalize(data_2d, interval=ManualInterval(vmin=vmin, vmax=vmax),
                              stretch=LinearStretch())
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(1, 1, 1)
    im = ax.imshow(data_2d, origin='lower', norm=norm)
    
    if xpixel and ypixel:
        plt.plot(xpixel, ypixel, marker='o', color='red', label='Selected Pixel')

    fig.colorbar(im, label=units)
    plt.xlabel('Pixel column')
    plt.ylabel('Pixel row')

    tmpfile = BytesIO()
    fig.savefig(tmpfile, format='png')
    encoded = base64.b64encode(tmpfile.getvalue()).decode('utf-8')
    

    html = '<img src=\'data:image/png;base64,{}\'>'.format(encoded)
    
    f=sys.argv[2]
    path=f+'/image.html'
    a="\n\n\n"
    b='JWST Image ' + typ + "\n\n"
    c=ifile + "\n"
    d=html + "\n\n"
    render_a = a.replace("\n", "<br />")
    render_b = b.replace("\n", "<br />")
    render_c = c.replace("\n", "<br />")
    render_d = d.replace("\n", "<br />")
    print('*****path', path, '******path')
    with open(path,'a') as f:
        f.write(render_a)
        f.write(render_b)
        f.write(render_c)
        f.write(render_d)


    if title:
        plt.title(title)


def overlay_catalog(data_2d, catalog, flux_limit=0, vmin=0, vmax=10,
                    title=None, units='MJy/str', ifile='', typ=''):
    """Function to generate a 2D image of the data, 
    with sources overlaid.
    
    data_2d : numpy.ndarray
        2D image to be displayed
        
    catalog : astropy.table.Table
        Table of sources
    
    flux_limit : float
        Minimum signal threshold to overplot sources from catalog.
        Sources below this limit will not be shown on the image.
        
    vmin : float
        Minimum signal value to use for scaling
        
    vmax : float
        Maximum signal value to use for scaling
        
    title : str
        String to use for the plot title
                
    units : str
        Units of the data. Used for the annotation in the
        color bar
    """
    norm = ImageNormalize(data_2d, interval=ManualInterval(vmin=vmin, vmax=vmax),
                              stretch=LogStretch())
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(1, 1, 1)
    im = ax.imshow(data_2d, origin='lower', norm=norm)
    
    for row in catalog:
        if row['aper_total_flux'].value > flux_limit:
            plt.plot(row['xcentroid'], row['ycentroid'], marker='o',
                     markersize='3', color='red')

    plt.xlabel('Pixel column')
    plt.ylabel('Pixel row')
    
    fig.colorbar(im, label=units)
    fig.tight_layout()
    plt.subplots_adjust(left=0.15)
    
    tmpfile = BytesIO()
    fig.savefig(tmpfile, format='png')
    encoded = base64.b64encode(tmpfile.getvalue()).decode('utf-8')
    

    html = '<img src=\'data:image/png;base64,{}\'>'.format(encoded)

    f=sys.argv[2]
    path=f+'/image.html'
    
    a="\n\n\n"
    b='JWST Image ' + typ + "\n\n"
    c=ifile + "\n"
    d=html + "\n\n"
    e="\n\n\n"

    render_a = a.replace("\n", "<br />")
    render_b = b.replace("\n", "<br />")
    render_c = c.replace("\n", "<br />")
    render_d = d.replace("\n", "<br />")
    render_e = e.replace("\n", "<br />")

    path2=f+'/tempascii.html'
    with open(path2,'w') as f2:
        print(ascii.write(catalog, f2))

    with open(path2, 'r') as r:
        fg=r.read()
        fg2=(str(fg)[:2000])



    print('*****path', path, '******path')
    with open(path,'a') as f:
        f.write(render_a)
        f.write(render_b)
        f.write(render_c)
        f.write(render_d)
        #print(ascii.write(catalog, f))
        f.write(fg2)
        f.write('....................')
        f.write(render_e)
    if title:
        plt.title(title)



    
if __name__ == "__main__":
    image_files(dct)

#End of code
