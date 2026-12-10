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
# \brief Writer for regular spatial grid set data of type Grid.DRegularGridSet in any supported format.
# 
class DRegularGridSetWriter(DRegularGridSetWriterBase):

    ##
    # \brief Constructs a <tt>DRegularGridSetWriter</tt> instance for the file <em>file_name</em> deducing the output format from its name.
    # 
    # \param file_name The output file path.
    # \param mode The open mode of the underlying file stream.
    # 
    # \throw Base.IOError if no matching output handler was found.
    # 
    def __init__(file_name: str, mode: OpenMode = Base.IOStream.OpenMode(60)) -> None: pass

    ##
    # \brief Constructs a <tt>DRegularGridSetWriter</tt> instance for the file <em>file_name</em> using the format identified by the string <em>fmt_str</em>.
    # 
    # \param file_name The output file path.
    # \param fmt_str The format identifier (e.g. the file extension associated with the format).
    # \param mode The open mode of the underlying file stream.
    # 
    # \throw Base.IOError if no matching output handler was found.
    # 
    def __init__(file_name: str, fmt_str: str, mode: OpenMode = Base.IOStream.OpenMode(60)) -> None: pass

    ##
    # \brief Constructs a <tt>DRegularGridSetWriter</tt> instance for the file <em>file_name</em> using the format described by <em>fmt</em>.
    # 
    # \param file_name The output file path.
    # \param fmt The Base.DataFormat instance describing the format.
    # \param mode The open mode of the underlying file stream.
    # 
    # \throw Base.IOError if no matching output handler was found.
    # 
    def __init__(file_name: str, fmt: Base.DataFormat, mode: OpenMode = Base.IOStream.OpenMode(12)) -> None: pass

    ##
    # \brief Constructs a <tt>DRegularGridSetWriter</tt> instance that wraps <em>ios</em> using the format identified by the string <em>fmt_str</em>.
    # 
    # \param ios The output stream to wrap.
    # \param fmt_str The format identifier (e.g. the file extension associated with the format).
    # 
    # \throw Base.IOError if no matching output handler was found.
    # 
    def __init__(ios: Base.IOStream, fmt_str: str) -> None: pass

    ##
    # \brief Constructs a <tt>DRegularGridSetWriter</tt> instance that wraps <em>ios</em> using the format described by <em>fmt</em>.
    # 
    # \param ios The output stream to wrap.
    # \param fmt The Base.DataFormat instance describing the format.
    # 
    # \throw Base.IOError if no matching output handler was found.
    # 
    def __init__(ios: Base.IOStream, fmt: Base.DataFormat) -> None: pass

    ##
    # \brief Returns the output data format descriptor.
    # 
    # \return The data format descriptor.
    # 
    def getDataFormat() -> Base.DataFormat: pass

    dataFormat = property(getDataFormat)
