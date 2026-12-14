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
# \brief Abstract base for classes that detect and assemble multi-conformer molecules from a stream of successive single-conformer input molecules.
# 
class MultiConfMoleculeInputProcessor(Boost.Python.instance):

    ##
    # \brief Contructs the \c MultiConfMoleculeInputProcessor instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c MultiConfMoleculeInputProcessor instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c MultiConfMoleculeInputProcessor instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Performs initial tests and setup tasks for <em>tgt_molgraph</em> as the new conformer collection target.
    # 
    # \param tgt_molgraph The molecular graph that will store the read conformers.
    # 
    # \return <tt>True</tt> if <em>tgt_molgraph</em> fulfills all prerequisites and was successfully initialized, and <tt>False</tt> otherwise.
    # 
    def init(tgt_molgraph: MolecularGraph) -> bool: pass

    ##
    # \brief Tells whether <em>conf_molgraph</em> is a conformer of the conformer collection target <em>tgt_molgraph</em>.
    # 
    # \param tgt_molgraph The conformer collection target.
    # \param conf_molgraph The molecular graph representing the conformer to check.
    # 
    # \return <tt>True</tt> if <em>conf_molgraph</em> could be identified as a conformer of tgt_molgraph, and <tt>False</tt> otherwise.
    # 
    def isConformation(tgt_molgraph: MolecularGraph, conf_molgraph: MolecularGraph) -> bool: pass

    ##
    # \brief Adds the set of atom 3D coordinates of <em>conf_molgraph</em> as a new conformer to <em>tgt_molgraph</em>.
    # 
    # \param tgt_molgraph The conformer collection target.
    # \param conf_molgraph The molecular graph representing the conformer to add.
    # 
    # \return <tt>True</tt> if the new conformer was added, and <tt>False</tt> if the addition failed.
    # 
    def addConformation(tgt_molgraph: MolecularGraph, conf_molgraph: MolecularGraph) -> bool: pass

    objectID = property(getObjectID)
