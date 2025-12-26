class student:
#     #common base class for all students
    def getdata(self,rollno,name,course):
        self.rollno=rollno
        self.name=name
        self.course=course

        def display(self):
            print("roll number: ",self.rollno)
            print("name: ",self.namee)
            print("course: ",self.course)

            #inheritance
            class test(student):
                def getmarks(self,marks):
                    self.marks=marks

                    def displaymarks(self):
                        print("total marks: ",self.marks)
                        

                        class sports:
                            def smarks(self,smarks):
                                self.smarks=smarks

                                def displaysmarks(self):
                                    print("sports marks: ",self.smarks)

                                    #multiple inheritance
                                    class result(test,sports):
                                        def calculategrade(self):
                                            m=self.marks+self.smarks
                                            if m>480:
                                                self.grade="distinction"
                                            elif m>360:
                                                self.grade="first class"
                                            elif m>240:
                                                self.grade="second class"
                                            else:
                                                self.grade="failed"
                                                print("result: ",self.grade)

                                                #main program

                                                r=int(input("enter roll number: "))
                                                n=input("enter name: ")
                                                c=input("enter coursee name:")
                                                m=int(input("enter marks"))
                                                s=int(input("enter sports marks:"))
                                                stud1=result()
                                                stud1.getdata(r,n,c)
                                                stud1.getmarks(m)
                                                stud1.smarks(s)
                                                stud1.display()
                                                stud1.displaymarks()
                                                stud1.displaysmarks()
                                                stud1.calculategrade()


