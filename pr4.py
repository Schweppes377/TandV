from abc import ABC,abstractmethod


class ProductMarket(ABC):
    all_objects=[]

    def __init__(self, subordinates):
        self.subordinates = subordinates

class Workers(ProductMarket):
    all_objects_workers = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(subordinates)
        self.name = name
        self.subordinated = subordinated
        #self.all_objects.append(self)
        #self.all_objects_workers.append(self)

class Rooms(ProductMarket):
    all_objects_rooms = []
    def __init__(self,name, subordinates=None,workers =None):
        super().__init__(subordinates)
        self.name = name
        self.workers = workers if workers is not None else []
        self.all_objects.append(self)
        self.all_objects_rooms.append(self)



class SeniorSalesman(Workers):
    all_objects_SeniorSalesman = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(name,salary,subordinates,subordinated)
        self.name = name
        if subordinates is None:
            subordinates = []
        if subordinated is None:
            subordinated = []
        self.all_objects.append(self)
        self.all_objects_workers.append(self)
        self.all_objects_SeniorSalesman.append(self)



class WharehouseManagers(Workers):
    all_objects_WharehouseManager = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(name, salary, subordinates, subordinated)
        if subordinates is None:
            subordinates = []
        if subordinated is None:
            subordinated = []
        self.all_objects.append(self)
        self.all_objects_workers.append(self)
        self.all_objects_WharehouseManager.append(self)

class WharehouseWorkers(Workers):
    all_objects_WharehouseWorker = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(name,salary,subordinates,subordinated)
        self.name = name
        if subordinates is None:
            subordinates = []
        if subordinated is None:
            subordinated = []
        self.all_objects.append(self)
        self.all_objects_workers.append(self)
        self.all_objects_WharehouseWorker.append(self)

class Salesman(Workers):
    all_objects_Salesman = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(name,salary,subordinates,subordinated)
        self.name = name
        if subordinates is None:
            subordinates = []
        if subordinated is None:
            subordinated = []
        self.all_objects.append(self)
        self.all_objects_workers.append(self)
        self.all_objects_Salesman.append(self)

class Director(Workers):
    all_objects_Director = []
    def __init__(self,name,salary, subordinates=None,subordinated=None):
        super().__init__(name,salary,subordinates,subordinated)
        self.name = name
        if subordinates is None:
            subordinates = []
        if subordinated is None:
            subordinated = []
        self.all_objects.append(self)
        self.all_objects_workers.append(self)
        self.all_objects_Director.append(self)


def Queries(arr,slot,instance):
    arr_result=[]
    for i in range(len(arr)):
        arr1 = getattr(arr[i], slot)
        if  instance in arr1:
            arr_result.append(arr[i].name)

    return arr_result





obj2 = WharehouseManagers("Mareeva Nastya",1000,[],[])
obj3 = WharehouseWorkers("Kynin Artem",1000,[], [obj2])
obj4 = SeniorSalesman("Matashow Vova",100,[],[])
obj5 = Salesman("Golev Semen",1000, [], [obj4])
obj6 = Rooms("main hall", [obj4],[obj4,obj5])
obj7 = Rooms("Wharehouse",[obj2],[obj2,obj3])
obj1 = Director("Zaicev Danya",1000, [obj2,obj4],[])

obj2.subordinated.extend([obj1])
obj4.subordinated.extend([obj1])
obj2.subordinates.extend([obj3])
obj4.subordinates.extend([obj5])

#print("весь магазин", len(Workers.all_objects_workers))

print("запрос 1",Queries(Rooms.all_objects_rooms,"workers", obj4))
print("запрос 2",Queries(Director.all_objects_Director,"subordinates", obj2))
print("запрос 3",Queries(Workers.all_objects_workers,"subordinated", obj1))
print("запрос 3",Queries(Workers.all_objects_workers,"subordinated", obj2)) #через рукопожатие


#print ("сотрудники магазина",Workers.all_objects_workers)
#print("помещения",Rooms.all_objects_rooms)
#print("весь магазин", ProductMarket.all_objects)
#print(Rooms.all_objects_rooms)