import cv2

giraffe=cv2.imread('images/giraffe.jpg',0)
cv2.imshow('giraffe',giraffe)
cv2.waitKey(0)

g=cv2.imread('images/giraffe.jpg')
cv2.imshow('normal',g)
(row,col)=g.shape[0:2]

grayimg=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY)
cv2.imshow('gray',grayimg)
cv2.waitKey(0)

for i in range(row):
    for j in range(col):
        g[i,j]=sum(g[i,j])*0.5

cv2.imshow('new',g)
cv2.waitKey(0)

u=cv2.imread('images/unicorn.jpg')
(row,col)=u.shape[0:2]
center=cv2.getRotationMatrix2D((col/2,row/2),45,2)
output=cv2.warpAffine(u,center,(col,row))
cv2.imshow('rotated',output)
cv2.waitKey(0)

edges=cv2.Canny(u,200,300)
cv2.imshow('edges',edges)
cv2.waitKey(0)

r=cv2.imread('images/rainbow.jpg')
cv2.imshow('normale',r)
hsvimg=cv2.cvtColor(r,cv2.COLOR_BGR2HSV)
cv2.imshow('rainbow',hsvimg)
cv2.waitKey(0)

cv2.destroyAllWindows()