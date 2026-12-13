class Stack:
    # ============================================================
    # 1. CODES D'ERREUR
    # ============================================================

    __STACK_ERROR_NONE = 0
    __STACK_ERROR_FULL = 1
    __STACK_ERROR_EMPTY = 2
    __STACK_ERROR_INVALID_STRUCTURE = 3
    __STACK_ERROR_INVALID_CAPACITY = 4
    __STACK_ERROR_INVALID_ELEMENT = 5

    __STACK_ERROR_MESSAGES = {
        __STACK_ERROR_NONE: "Aucune erreur",
        __STACK_ERROR_FULL: "Impossible d'empiler : pile pleine",
        __STACK_ERROR_EMPTY: "Impossible de dépiler ou consulter le sommet : pile vide",
        __STACK_ERROR_INVALID_STRUCTURE: "Structure de pile invalide",
        __STACK_ERROR_INVALID_CAPACITY: "Capacité de pile invalide",
        __STACK_ERROR_INVALID_ELEMENT: "Élément invalide : 'None' n'est pas autorisé"
    }

    # ============================================================
    # 2. CODES D'INFORMATION
    # ============================================================

    __STACK_STATUS_NONE = 0
    __STACK_STATUS_MIN_CAPACITY_APPLIED = 1

    __STACK_STATUS_MESSAGES = {
        __STACK_STATUS_NONE: "Fonctionnement normal",
        __STACK_STATUS_MIN_CAPACITY_APPLIED:
            "Capacité minimale appliquée à la pile"
    }

    def __init__(self,size):

        if not isinstance(size,int):
            raise ValueError("La capacité doit-être un entier.")

        self.__current_size = 0
        self.__error_code = 0
        self.__status = 0

        if size < 5:
            self.__max_size = 5
            self.__status = Stack.__STACK_STATUS_MIN_CAPACITY_APPLIED
        else:
            self.__max_size = size
            self.__status = Stack.__STACK_STATUS_NONE

        self.__lifo = [None]*self.__max_size
        self.__error_code =Stack.__STACK_ERROR_NONE


    def is_full(self):
        return self.__current_size == self.__max_size

    def is_empty(self):
        return self.__current_size == 0

    def peek(self):
        if not self.is_empty():
            self.__error_code = Stack.__STACK_ERROR_NONE
            return self.__lifo[self.__current_size - 1]
        else:
            self.__error_code = Stack.__STACK_ERROR_EMPTY
            return None

    def pop(self):
        if not self.is_empty():
            # calculer l'index du sommet
            current_index = self.__current_size - 1
            # récupérer la valeur du sommet
            element = self.__lifo[current_index]
            # libérer l'emplacement
            self.__lifo[current_index] = None

            self.__current_size -= 1
            self.__error_code = Stack.__STACK_ERROR_NONE

            return element
        else:
            self.__error_code = Stack.__STACK_ERROR_EMPTY
            return None

    def push(self,element):
        if element is None:
            self.__error_code = Stack.__STACK_ERROR_INVALID_ELEMENT
            return None

        if self.is_full():
            self.__error_code = Stack.__STACK_ERROR_FULL
            return None
        #calculer du prochain élément libre
        current_index = self.__current_size

        #Ajoouter l'élément au sommet
        self.__lifo[current_index] = element

        # actualisation
        self.__current_size += 1
        self.__error_code = Stack.__STACK_ERROR_NONE

    def get_error_code(self):
        return self.__error_code

    def get_status(self):
        return self.__status

    def get_error_message(self):
        return self.__STACK_ERROR_MESSAGES.get(self.__error_code)

    def get_status_message(self):
        return self.__STACK_STATUS_MESSAGES.get(self.__status)

    def get_lifo(self):
        return self.__lifo.copy()

    def get_size(self):
        return self.__current_size