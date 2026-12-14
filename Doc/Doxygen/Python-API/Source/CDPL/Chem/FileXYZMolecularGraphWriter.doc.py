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
# \brief Writer for files storing molecular graph data in <em>XYZ</em> format to an output stream.
# 
# The writer implements the Base.DataWriter interface for molecular graphs and emits one record per call to write(). The configuration of the output formatting is controlled by the I/O-related control parameters registered for the writer instance.
# 
# \since 1.1
# 
class FileXYZMolecularGraphWriter(MolecularGraphWriterBase):

    ##
    # \brief Constructs a <tt>FileXYZMolecularGraphWriter</tt> instance that opens the file <em>file_name</em> in the given mode.
    # 
    # \param file_name The output file path.
    # \param mode The open mode of the underlying file stream.
    # 
    # \throw Base.IOError if the file could not be opened.
    # 
    def __init__(file_name: str, mode: Base.IOStream.OpenMode = Base.IOStream.OpenMode.IN | Base.IOStream.OpenMode.OUT | Base.IOStream.OpenMode.TRUNC | Base.IOStream.OpenMode.BIN) -> None: pass
