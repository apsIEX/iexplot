import os
import numpy as np

def make_table_array(start_stop_step_lists):
    """
    same is iexcode make_table - new name

    Creates and returns a np.array with values based on StartStopStepList
    StartStopStepList is a list of lists defining regions for a table array
              StartStopStepList[[start1,stop1,step1],[start1,stop1,step1],...]
    Automatically removes duplicates and sorts into ascending order
    if you want descending
               myarray=XAS_Table(StartStopStepLists)[::-1]

              
    """
    table_array=np.array([])
    if type(start_stop_step_lists[0]) is not list:
        start = start_stop_step_lists[0]
        stop = start_stop_step_lists[1]
        step = start_stop_step_lists[2]
        j = start
        while j<=stop:
            table_array=np.append(table_array, j)
            j+=step
    else:
        for i in range(0,len(start_stop_step_lists)):
            if type(start_stop_step_lists[i]) != list:
                print("start_stop_step_lists must be a list of list")
            start=start_stop_step_lists[i][0]
            stop=start_stop_step_lists[i][1]
            step=start_stop_step_lists[i][2]
            if stop <= start:
                print('start_stop_step_lists needs to be in assending order')
            j=start
            while j<=stop:
                table_array=np.append(table_array, j)
                j+=step
    table_array=np.unique(table_array)#removing duplicate
    table_array=np.sort(table_array) #sort into ascending order    
    return table_array

def make_nstack_list(obj,*nums,**kwargs):
    """
    obj is ndata object (e.g. data.AD or data.mda or data.mda[scanNum].EA)
    nums is scanNum or EAnum
    **kwargs from make_num_list):
        none
    """
    
    nData_list=[]
    scanNum_list = make_num_list(*nums,**kwargs)
    for scanNum in scanNum_list:
        nData_list.append(obj[scanNum])
    return nData_list

def make_num_list(*nums, **kwargs):
    """
    Making a shortlist based on *num
    *num =>
        nums: for a single scan
        first,last: for all numbers between and including first and last; last can be inf
        first,last,countby: to load a subset
        [num1,num2]: to load a subset does not need to be consecutive  
    """

    kwargs.setdefault('debug', False)

    if kwargs['debug']:
        print('make_num_list')
        print('nums:', nums)

    # Single argument
    if len(nums) == 1:
        if isinstance(nums[0], int):
            return [nums[0]]
        elif isinstance(nums[0], list):
            return nums[0]
        else:
            print(nums, 'make_num_list error: nums not a valid argument')
            return None

    # Range arguments
    elif len(nums) in (2, 3):

        if not all(isinstance(n, (int, float)) for n in nums):
            print(nums, 'make_num_list error: nums must be numeric')
            return None

        first = nums[0]
        last = nums[1]
        countby = nums[2] if len(nums) == 3 else 1

        return list(range(int(first), int(last) + int(countby), int(countby)))

    else:
        print(nums, 'make_num_list error: nums not a valid argument')
        return None


def _shortlist(*nums,llist,**kwargs):
    """
    Making a shortlist based on *num
    *num =>
        nums: for a single scan
        inf: for all num in longlist
        first,last: for all numbers between and including first and last; last can be inf
        first,last,countby: to load a subset
        [num1,num2]: to load a subset of scans
    kwargs:
        debug=False
    """
    kwargs.setdefault("debug",False)
    
    if kwargs['debug']:
        print('\n_shortlist')
        print("\tnums: ",nums)
        print("\tllist",llist)

    llist.sort()

    ### dealing with inf
    last = llist[-1]
    if np.inf in nums:
        numslist = list(nums)
        numslist[numslist.index(np.inf)] = last
        nums = tuple(numslist)

    #creating number list
    num_list = make_num_list(*nums)
    shortlist = []
    for n in num_list: 
        if n in llist:
            shortlist.append(n)
    if kwargs["debug"]:
        print("shortlist: ",shortlist)
    return shortlist

    
def take_closest_value(my_list,my_number):
    """
    Given a list of integers, I want to find which number is the closest to a number x.
    
    Previously: TakeClosest
    """
    return min(my_list, key=lambda x:abs(x-my_number))

#########################################################################################################
def list_files_in_directory(directory_path):
    """Returns a list of all files in a directory."""
    files_list = []
    with os.scandir(directory_path) as entries:
        for entry in entries:
            if entry.is_file():
                files_list.append(entry.name)
    return files_list


def _dirScanNumList(path,prefix,extension):
    """
    returns a list of scanNumbers for all files with prefix and extension in path
    """
    #so that path ends in /
    path = os.path.join(path,'')

    #getting and updating directory info
    allfiles = list_files_in_directory(path)
    #print(allfiles)

    split=prefix[-1] 
    allfiles_prefix = [x for (i,x) in enumerate(allfiles) if allfiles[i].split(split)[0]==prefix[:-1]] 
    #print(allfiles_prefix)

    allfiles_dtype = [x for (i,x) in enumerate(allfiles_prefix) if allfiles_prefix[i].split('.')[-1]==extension]
    #print(allfiles_dtype)

    allscanNumList = [int(allfiles_dtype[i][allfiles_dtype[i].find('_')+1:allfiles_dtype[i].find('_')+5]) for (i,x) in enumerate(allfiles_dtype)]
    #print(allscanNumList)

    return allscanNumList       

def  _create_dir_shortlist(*scanNums,path,prefix,ext, **kwargs):
    """
  *scanNums =>
        scanNums: for a single scan
        inf: for all num in longlist
        first,last: for all numbers between and including first and last; last can be inf
        first,last,countby: to load a subset
        [num1,num2]: to load a subset of scans
    path = full path to directory of files
    prefix = part of filename up to number
    ext = filename extension

    **kwargs:
        excluded_list 
        overwrite
    """
    kwargs.setdefault('debug',False)
    kwargs.setdefault('overwrite',True)
    kwargs.setdefault('excluded_list',[])

    if kwargs['debug']:
        print("\n_create_shortlist")
        print('\tscans : ',scanNums)
        print('\tkwargs:',kwargs)

    longlist = _dirScanNumList(path,prefix,ext)
    if len(longlist)<1:
        return []
    shortlist = _shortlist(*scanNums,llist=longlist,**kwargs)
    if kwargs['overwrite'] == False: #only load new scans
        shortlist =[x for x in shortlist if x not in kwargs['excluded_list']]
        #remove duplicates if any
        shortlist.sort() 
    return shortlist

def get_nested_dict_value(d, key):
    """
    Search for a key in a nested dictionary and return its value.
    d = the dictionary to search (can be nested)
    key = he key to search for
    
    Returns:
    --------
    The value associated with the key, or None if not found
    """
    # Check if key exists at the top level
    if key in d:
        return d[key]
    
    # Search recursively in nested dictionaries
    for value in d.values():
        if isinstance(value, dict):
            result = get_nested_dict_value(value, key)
            if result is not None:
                return result
    
    return None