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
# \brief Writer for Pharm.FeatureContainer data in any supported format.
# 
class FeatureContainerWriter(FeatureContainerWriterBase):

    ##
    # \brief Constructs a <tt>FeatureContainerWriter</tt> instance for the file <em>file_name</em> using the format deduced from the file name extension.
    # 
    # \param file_name The output file path.
    # \param mode Flags specifying the file open mode.
    # 
    # \throw Base.IOError if no output handler for the file extension is registered.
    # 
    def __init__(file_name: str, mode: Base.IOStream.OpenMode = Base.IOStream.OpenMode.IN | Base.IOStream.OpenMode.OUT | Base.IOStream.OpenMode.TRUNC | Base.IOStream.OpenMode.BIN) -> None: pass

    ##
    # \brief Constructs a <tt>FeatureContainerWriter</tt> instance for the file <em>file_name</em> using the format identified by <em>fmt_str</em>.
    # 
    # \param file_name The output file path.
    # \param fmt_str The format identifier (e.g. the file extension associated with the format).
    # \param mode Flags specifying the file open mode.
    # 
    # \throw Base.IOError if no output handler for <em>fmt_str</em> is registered.
    # 
    def __init__(file_name: str, fmt_str: str, mode: Base.IOStream.OpenMode = Base.IOStream.OpenMode.IN | Base.IOStream.OpenMode.OUT | Base.IOStream.OpenMode.TRUNC | Base.IOStream.OpenMode.BIN) -> None: pass

    ##
    # \brief Constructs a <tt>FeatureContainerWriter</tt> instance for the file <em>file_name</em> using the format described by <em>fmt</em>.
    # 
    # \param file_name The output file path.
    # \param fmt The Base.DataFormat instance describing the format.
    # \param mode Flags specifying the file open mode.
    # 
    # \throw Base.IOError if no output handler for <em>fmt</em> is registered.
    # 
    def __init__(file_name: str, fmt: Base.DataFormat, mode: Base.IOStream.OpenMode = Base.IOStream.OpenMode.IN | Base.IOStream.OpenMode.BIN) -> None: pass

    ##
    # \brief Constructs a <tt>FeatureContainerWriter</tt> instance for the output stream <em>os</em> using the format identified by <em>fmt_str</em>.
    # 
    # \param os The output stream.
    # \param fmt_str The format identifier (e.g. the file extension associated with the format).
    # 
    # \throw Base.IOError if no output handler for <em>fmt_str</em> is registered.
    # 
    def __init__(os: Base.OStream, fmt_str: str) -> None: pass

    ##
    # \brief Constructs a <tt>FeatureContainerWriter</tt> instance for the output stream <em>os</em> using the format described by <em>fmt</em>.
    # 
    # \param os The output stream.
    # \param fmt The Base.DataFormat instance describing the format.
    # 
    # \throw Base.IOError if no output handler for <em>fmt</em> is registered.
    # 
    def __init__(os: Base.OStream, fmt: Base.DataFormat) -> None: pass

    ##
    # \brief Returns the output data format descriptor.
    # 
    # \return The data format descriptor.
    # 
    def getDataFormat() -> Base.DataFormat: pass

    dataFormat = property(getDataFormat)
