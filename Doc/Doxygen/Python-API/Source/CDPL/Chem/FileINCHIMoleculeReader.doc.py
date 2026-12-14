#
# This file is part of the Chemical Data Processing Toolkit
#
# Copyright (C) Thomas Seidel <thomas.seidel@univie.ac.at>
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public
# License as published by the Free Software Foundation; either
# version 2 of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this program; see the file COPYING. If not, write to
# the Free Software Foundation, Inc., 59 Temple Place - Suite 330,
# Boston, MA 02111-1307, USA.
#

##
# \brief Reader for files storing molecule data in the <em>IUPAC International Chemical Identifier (InChI)</em> [\ref INCHI] format.
# 
# <tt>FileINCHIMoleculeReader</tt> implements the conversion of <em>InChI</em> strings (or strings with auxiliary <em>InChI</em> information) to corresponding Chem.Molecule instances by means of a wrapped <tt>INCHIMoleculeReader</tt> instance.
# 
# 
# 
# <tt>FileINCHIMoleculeReader</tt> can be configured with the following control-parameters:
# 
# <table>
#  <tr><th>Control-Parameter</th><th>Default Value (see Chem.ControlParameterDefault)</th><th>Description</th></tr>
#  <tr><td>Chem.ControlParameter.STRICT_ERROR_CHECKING</td><td><tt>False</tt></td><td>Specifies whether non-fatal recoverable errors should be ignored or cause a read operation to fail</td></tr>
#  <tr><td>Chem.ControlParameter.INCHI_INPUT_OPTIONS</td><td><tt>""</tt></td><td>Specifies options for <em>InChI</em> input</td></tr>
# </table>
# 
class FileINCHIMoleculeReader(MoleculeReaderBase):

    ##
    # \brief Constructs a <tt>FileINCHIMoleculeReader</tt> instance that opens the file <em>file_name</em> in the given mode.
    # 
    # \param file_name The input file path.
    # \param mode The open mode of the underlying file stream.
    # 
    # \throw Base.IOError if the file could not be opened.
    # 
    def __init__(file_name: str, mode: Base.IOStream.OpenMode = Base.IOStream.OpenMode.IN | Base.IOStream.OpenMode.BIN) -> None: pass
