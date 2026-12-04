/* 
 * MoleculeReaderExport.cpp 
 *
 * This file is part of the Chemical Data Processing Toolkit
 *
 * Copyright (C) 2003 Thomas Seidel <thomas.seidel@univie.ac.at>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public License
 * along with this library; see the file COPYING. If not, write to
 * the Free Software Foundation, Inc., 59 Temple Place - Suite 330,
 * Boston, MA 02111-1307, USA.
 */


#include "CDPL/Chem/Molecule.hpp"

#include "Base/DataReaderExport.hpp"
#include "Util/CompoundDataReaderExport.hpp"
#include "Util/MultiFormatDataReaderExport.hpp"

#include "ClassExports.hpp"

#ifdef _MSC_VER

template class __declspec(dllimport) CDPL::Base::DataReader<CDPL::Chem::Molecule>;

#endif // _MSC_VER


void CDPLPythonChem::exportMoleculeReader()
{
    using namespace CDPL;

    CDPLPythonBase::DataReaderExport<Chem::Molecule>("MoleculeReaderBase", "mol");
    CDPLPythonBase::DataReaderExport<Chem::MolecularGraph>("MolecularGraphReaderBase", "molgraph");
    CDPLPythonUtil::CompoundDataReaderExport<Chem::Molecule>("CompoundMoleculeReader");
    CDPLPythonUtil::MultiFormatDataReaderExport<Chem::Molecule>("MoleculeReader");
}
