from PIL import Image
import os

from Facenet import Facenet
import sys
os.environ["CUDA_VISIBLE_DEVICES"] = "-1IM"

if __name__ == "__main__":
    model = Facenet()
    a = 1
    print("-------------------The functions of the facial recognition system are as follows.------------------")
    print("1.Upload photos for storage.")
    print("2.Perform facial recognition.")
    print("Please enter the function number you need:")
    func = int(input())
    if func == 1:
        with open('predi_phtot.txt','a') as ff:
            print("Please enter the photo path.")
            lujing = input()
            lujing = str(lujing)+'\n'
            ff.write(lujing)

    if func == 2:
        while True:
            image_1 = input('Input image_1 filename:')
            try:
                image_1 = Image.open(image_1)
                break
            except:
                print('Image_1 Open Error! Try again!')
                continue

            # image_2 = input('Input image_2 filename:')
            # try:
            #     image_2 = Image.open(image_2)
            # except:
            #     print('Image_2 Open Error! Try again!')
            #     continue
        path_file = 'D:\\facenet\predi_phtot.txt'
        with open(path_file, 'r') as file:
            for line in file:
                print("&&&&")
                line = line.strip()
                image_2 = Image.open(line)
                probability = model.compare(image_1, image_2)
                if probability < 0.75:
                    print(probability)
                    print("Recognition successful!")
                    path = "../module/datasets/successful.mp3"
                    os.system('mplayer %s' % path)
                    a = 0
                    break
            if a == 1:
                print("Rcongnition failde!")
                path = "../module/datasets/successful.mp3"
                os.system('mplayer %s' % path)