"""
Docstring for iexplot.IEX_pkg
This folder keeps all the formating for handeling the file structure
of the IEX data format 

IEX_nData is the parent class
The IEX_[].py are all for the loading and extracting the data into then Data object
The Plot_[].py add plotting methods to this object

"""
# iexplot

from iexplot.IEX_pkg.IEX_nData import *
from iexplot.pynData import *

from iexplot.utilities import *
from iexplot.plotting import *
from iexplot.fitting import *
from iexplot.video_utilities import *
from iexplot.mda_quick_plot import *
from iexplot.XAS_utilities import *

IEXdata = IEX_nData

try:
    from iexplot.IEX_pkg.Plot_IT import *
except:
    pass