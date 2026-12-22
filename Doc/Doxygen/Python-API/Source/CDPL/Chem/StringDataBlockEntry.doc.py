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
# \brief Represents a data item consisting of a header and a data payload.
# 
# Used to represent the individual entries in the structure or reaction data block of an <em>MDL SD-</em> or <em>RD-File</em> record.
# 
# \see [\ref CTFILE]
# 
class StringDataBlockEntry(Boost.Python.instance):

    ##
    # \brief Constructs a <tt>StringDataBlockEntry</tt> instance with an empty data header and content.
    # 
    def __init__() -> None: pass

    ##
    # \brief Contructs a copy of the \c StringDataBlockEntry instance \a entry.
    # \param entry The \c StringDataBlockEntry instance to copy.
    # 
    def __init__(entry: StringDataBlockEntry) -> None: pass

    ##
    # \brief Constructs a <tt>StringDataBlockEntry</tt> instance with the specified data header and content.
    # 
    # \param header The data header.
    # \param data The data content.
    # 
    def __init__(header: str, data: str) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c StringDataBlockEntry instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c StringDataBlockEntry instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Replaces the current state with a copy of the state of the \c StringDataBlockEntry instance \a entry.
    # \param entry The \c StringDataBlockEntry instance to copy.
    # \return \a self.
    # 
    def assign(entry: StringDataBlockEntry) -> StringDataBlockEntry: pass

    ##
    # \brief Returns the data header.
    # 
    # \return The data header.
    # 
    def getHeader() -> str: pass

    ##
    # \brief Sets the data header.
    # 
    # \param header The new data header.
    # 
    def setHeader(header: str) -> None: pass

    ##
    # \brief Returns the stored data content.
    # 
    # \return The stored data content.
    # 
    def getData() -> str: pass

    ##
    # \brief Sets the data content.
    # 
    # \param data The new data content.
    # 
    def setData(data: str) -> None: pass

    ##
    # \brief Equality comparison operator.
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if the data entry headers and values compare equal, and <tt>False</tt> otherwise.
    # 
    def __eq__(entry: StringDataBlockEntry) -> bool: pass

    ##
    # \brief Inequality comparison operator.
    # 
    # The result is equivalent to <tt>!(self == entry)</tt>.
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if the data headers and/or values compare non-equal, and <tt>False</tt> otherwise. 
    # 
    # \see \__eq\__()
    # 
    def __ne__(entry: StringDataBlockEntry) -> bool: pass

    ##
    # \brief Less-than-or-equal comparison operator (lexicographic ordering by header, then data).
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if <tt>self</tt> is less than or equal to <em>entry</em>, and <tt>False</tt> otherwise.
    # 
    def __le__(entry: StringDataBlockEntry) -> bool: pass

    ##
    # \brief Greater-than-or-equal comparison operator (lexicographic ordering by header, then data).
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if <tt>self</tt> is greater than or equal to <em>entry</em>, and <tt>False</tt> otherwise.
    # 
    def __ge__(entry: StringDataBlockEntry) -> bool: pass

    ##
    # \brief Less-than comparison operator (lexicographic ordering by header, then data).
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if <tt>self</tt> is less than <em>entry</em>, and <tt>False</tt> otherwise.
    # 
    def __lt__(entry: StringDataBlockEntry) -> bool: pass

    ##
    # \brief Greater-than comparison operator (lexicographic ordering by header, then data).
    # 
    # \param entry The other <tt>StringDataBlockEntry</tt> instance to be compared with.
    # 
    # \return <tt>True</tt> if <tt>self</tt> is greater than <em>entry</em>, and <tt>False</tt> otherwise.
    # 
    def __gt__(entry: StringDataBlockEntry) -> bool: pass

    objectID = property(getObjectID)

    header = property(getHeader, setHeader)

    data = property(getData, setData)
