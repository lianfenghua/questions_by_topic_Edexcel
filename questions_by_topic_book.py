# -*- coding: utf-8 -*-
from pathlib import Path
import pandas as pd
from pylatex import Document, Package, Enumerate, Command
from pylatex.utils import NoEscape
from pylatex.basic import NewPage, LineBreak, NewLine
import os


def read_data(excel_file, unit_name):
    df = pd.read_excel(Path(excel_file).absolute(), sheet_name=unit_name,
                       header=[0, 1],
                       index_col=0)
    df = df.astype(str)
    return df        


class TEX_writer:
    def __init__(self, unit_longname, author):
        # qp doc
        qp_document_options = ["a4paper", "11pt"]
        qp_geometry_options = {"left": "1.9cm", "right": "3.1cm",
                                "top": "1.8cm", "bottom": "1.8cm",
                                "marginparsep": "0.6cm", "marginparwidth": "1.3cm"}
        self.qp_doc = Document(documentclass='book',
                               document_options=qp_document_options,
                               fontenc='T1', # times new roman
                                geometry_options=qp_geometry_options
                               )
        # packages
        self.qp_doc.packages.append(Package('mathptmx'))
        self.qp_doc.packages.append(Package('enumitem'))
        self.qp_doc.packages.append(Package('graphicx')) # load one-page pdf
        self.qp_doc.packages.append(Package('fancyhdr')) # head and foot
        self.qp_doc.packages.append(Package('xcolor', options='svgnames'))
        self.qp_doc.append(NoEscape(r'\newcommand*{\plogo}{\fbox{$\mathcal{M}$}}'))
        self.qp_doc.packages.append(Package('PTSerif'))
        self.qp_doc.packages.append(Package('adjustbox', options='export'))
        self.qp_doc.packages.add(Package('grffile', options=['encoding', 'filenameencoding=utf8']))
        # title page
        self.qp_doc.append(NoEscape(r'\begin{titlepage}'))
        self.qp_doc.append(NoEscape(r'\centering'))
        self.qp_doc.append(NoEscape(r'\setlength{\unitlength}{0.6\textwidth}'))
        self.qp_doc.append(NoEscape(r'{\color{LightGoldenrod}\resizebox*{\unitlength}{\baselineskip}{\rotatebox{90}{$\}$}}}\\[\baselineskip]'))
        self.qp_doc.append(NoEscape(r'\textcolor{Sienna}{\textit{\Huge The Questions by Topic for %s}}\\[\baselineskip]' % unit_longname))
        self.qp_doc.append(NoEscape(r'{\color{RosyBrown}\Large An exercise book}\\'))
        self.qp_doc.append(NoEscape(r'{\color{LightGoldenrod}\resizebox*{\unitlength}{\baselineskip}{\rotatebox{-90}{$\}$}}}'))
        self.qp_doc.append(NoEscape(r'\vfill'))
        self.qp_doc.append(NoEscape(r'{\Large\textbf{AL Mathematics}}\\'))
        self.qp_doc.append(NoEscape(r'\vfill'))
        self.qp_doc.append(NoEscape(r'\plogo\\[0.5\baselineskip]'))
        # self.qp_doc.append(NoEscape(r'The Publisher'))
        self.qp_doc.append(NoEscape(r'\end{titlepage}'))
        # contents
        self.qp_doc.append(NoEscape(r'\tableofcontents'))
        # header and footer
        self.qp_doc.append(NoEscape(r'\pagestyle{fancy}'))
        self.qp_doc.append(NoEscape(r'\fancyhead{}'))
        self.qp_doc.append(NoEscape(r'\fancyhead[RE, LO]{\leftmark}'))
        self.qp_doc.append(NoEscape(r'\fancyhead[LE, RO]{\thepage}'))
        self.qp_doc.append(NoEscape(r'\fancyfoot{}'))
        
        # ms doc
        ms_document_options = ["a4paper", "11pt"]
        ms_geometry_options = {"left": "1.4cm", "right": "1.4cm",
                               "top": "1cm", "bottom": "1.7cm",
                               "headsep": "8pt"}
                            #    "top": "0.2cm", "bottom": "1.2cm"}
        self.ms_doc = Document(documentclass='book',
                               document_options=ms_document_options,
                               fontenc='T1', # times new roman
                               geometry_options=ms_geometry_options)
        self.ms_doc.packages.append(Package('mathptmx'))
        self.ms_doc.packages.append(Package('enumitem'))
        self.ms_doc.packages.append(Package('pdfpages')) # load multi-page pdf
        self.ms_doc.packages.append(Package('etoolbox'))
        self.ms_doc.packages.append(Package('fancyhdr')) # head and foot
        # self.ms_doc.packages.append(Package('xcolor', options='svgnames'))
        self.ms_doc.append(NoEscape(r'\newcommand*{\plogo}{\fbox{$\mathcal{M}$}}'))
        self.ms_doc.packages.append(Package('PTSerif'))
        self.ms_doc.packages.append(Package('adjustbox', options='export'))
        self.ms_doc.packages.add(Package('grffile', options=['encoding', 'filenameencoding=utf8']))
        # define some commands for loading pdf
        self.ms_doc.append(NoEscape(r'\makeatletter'))
        self.ms_doc.append(NoEscape(r'\pretocmd{\includepdf}{\def\victor@dynpage{\victor@firstpage\global\let\victor@dynpage\relax}}'))
        self.ms_doc.append(NoEscape(r'\newcommand*\dynpage[1]{\def\victor@firstpage{#1}\victor@dynpage}'))
        self.ms_doc.append(NoEscape(r'\makeatother'))
        # title page
        self.ms_doc.append(NoEscape(r'\begin{titlepage}'))
        self.ms_doc.append(NoEscape(r'\centering'))
        self.ms_doc.append(NoEscape(r'\setlength{\unitlength}{0.6\textwidth}'))
        self.ms_doc.append(NoEscape(r'{\color{LightGoldenrod}\resizebox*{\unitlength}{\baselineskip}{\rotatebox{90}{$\}$}}}\\[\baselineskip]'))
        self.ms_doc.append(NoEscape(r'\textcolor{Sienna}{\textit{\Huge The Questions by Topic for %s}}\\[\baselineskip]' % unit_longname))
        self.ms_doc.append(NoEscape(r'{\color{RosyBrown}\Large An exercise book}\\'))
        self.ms_doc.append(NoEscape(r'{\color{LightGoldenrod}\resizebox*{\unitlength}{\baselineskip}{\rotatebox{-90}{$\}$}}}'))
        self.ms_doc.append(NoEscape(r'\vfill'))
        self.ms_doc.append(NoEscape(r'{\Large\textbf{AL Mathematics}}\\'))
        self.ms_doc.append(NoEscape(r'\vfill'))
        self.ms_doc.append(NoEscape(r'\plogo\\[0.5\baselineskip]'))
        # self.qp_doc.append(NoEscape(r'The Publisher'))
        self.ms_doc.append(NoEscape(r'\end{titlepage}'))
        # contents
        self.ms_doc.append(NoEscape(r'\tableofcontents'))
        # header and footer
        self.ms_doc.append(NoEscape(r'\pagestyle{fancy}'))
        self.ms_doc.append(NoEscape(r'\fancyhead{}'))
        self.ms_doc.append(NoEscape(r'\fancyhead[RE, LO]{\leftmark}'))
        self.ms_doc.append(NoEscape(r'\fancyhead[LE, RO]{\thepage}'))
        self.ms_doc.append(NoEscape(r'\fancyfoot{}'))
        
    def create_chapter(self, chapter_title):
        self.qp_doc.append(NoEscape(r'\chapter{%s}' % chapter_title))
        self.ms_doc.append(NoEscape(r'\chapter{%s}' % chapter_title))
        
    def create_enum(self):
        qp_enumerate_options = ["leftmargin=1.4cm", "rightmargin=1.3cm",
                                "itemindent=0cm", "listparindent=0cm",
                                "labelsep=0.1cm", "labelwidth=0.7cm",
                                "align=left",
                                "parsep=1em",
                                NoEscape(r"label=\textbf{\arabic*}")]
        ms_enumerate_options = ["leftmargin=0cm", "rightmargin=0cm",
                                "itemindent=0cm", "listparindent=0cm",
                                "labelsep=0.1cm", "labelwidth=0.7cm",
                                "align=left",
                                "parsep=1em",
                                NoEscape(r"label=\textbf{\arabic*}")]
        with self.qp_doc.create(Enumerate(options=qp_enumerate_options)) as qp_enum:
            with self.ms_doc.create(Enumerate(options=ms_enumerate_options)) as ms_enum:
                return qp_enum, ms_enum
        
    def add_one_question(self, enum, question_source, qp_path):
        enum.append(NewPage())
        enum.add_item(NoEscape(question_source)) # use question source
        # enum.add_item(NoEscape(r'Question:')) # do not use question source
        enum.append(LineBreak())
        enum.append(NewLine())
        enum.append(Command('includegraphics',
                            options=NoEscape(r'width=\linewidth'),
                            arguments=NoEscape(qp_path)))
        qp_continue_path = r'%s_continue' % (qp_path)
        if os.path.isfile(qp_continue_path + '.pdf'):
            enum.append(NewPage())
            # enum.append(LineBreak()) # Linebreak和Newline都不能加，否则会编码错误
            # enum.append(NewLine())
            enum.append(Command('includegraphics',
                                options=NoEscape(r'width=\linewidth'),
                                arguments=NoEscape(qp_continue_path)))
        
    def add_one_answer(self, enum, question_source, ms_path):
        ms_options = [NoEscape(r'pages=-'),
                      NoEscape(r'pagecommand=\dynpage{\item %s}' % question_source)]
        enum.append(Command('includepdf',
                            options=ms_options,
                            arguments=NoEscape(ms_path)))
        
    def save_tex(self, filepath):
        self.qp_doc.generate_tex(filepath=filepath)
        self.ms_doc.generate_tex(filepath=filepath+' ms')
        
    def save_pdf(self, filepath):
        self.qp_doc.generate_pdf(filepath=filepath, clean_tex=True)
        self.ms_doc.generate_pdf(filepath=filepath+' ms', clean_tex=True)


def get_information_for_tex(unit_name, year, month, question_number):
    # get unit code
    unit_code = {'P1': 'WMA11_01',
                 'P2': 'WMA12_01',
                 'P3': 'WMA13_01',
                 'P4': 'WMA14_01',
                 'FP1': 'WFM01_01',
                 'FP2': 'WFM02_01',
                 'FP3': 'WFM03_01',
                 'M1': 'WME01_01',
                 'M2': 'WME02_01',
                 'M3': 'WME03_01',
                 'S1': 'WST01_01',
                 'S2': 'WST02_01',
                 'S3': 'WST03_01',
                 'D1': 'WDM11_01'}
    
    # [WMA11-01/Jan2019/q1.b]
    question_source = r'{[%s/%s%s/q%s]}' % \
        (unit_code[unit_name].replace('_', '-'), month, str(year), question_number)
    # WMA11_01_que_Jan2019_q1
    qp_file = r'%s_que_%s%s_q%s' % \
        (unit_code[unit_name], month, str(year), question_number.split('.')[0])
    # WMA11_01_rms_Jun2019_q1
    ms_file = r'%s_rms_%s%s_q%s' % \
        (unit_code[unit_name], month, str(year), question_number.split('.')[0])
    # P1/2022/WMA11_01_que_Jan2019_q1
    qp_path = r'%s/%s/%s' % (unit_name, year, qp_file)
    # P1/2022/WMA11_01_rms_Jun2019_q1
    ms_path = r'%s/%s/%s' % (unit_name, year, ms_file)
    return question_source, qp_path, ms_path


if __name__ == "__main__":
    """
    pastpaper information:
        unit_name: P1, P2, P3, P4, FP1, FP2, FP3, M1, M2, M3, S1, S2, S3, D1
        year: 2022, 2021, 2020, ...
        month: Jan, Jun, Oct
        question_number: 1, 2, ...
        
        resource_type: que, rms
    """
    ##########################################################################
    # what do you want?
    unit_name = r'P2'
    start_year = 2023
    end_year = 2019
    # subset = False
    subset = True
    ##########################################################################
    
    # get more
    if subset:
        excel_file = r'Questions by topic subset.xlsx'
    else:
        excel_file = r'Questions by topic.xlsx'
    
    unit_longname = {'P1': 'Pure Mathematics 1',
                     'P2': 'Pure Mathematics 2',
                     'P3': 'Pure Mathematics 3',
                     'P4': 'Pure Mathematics 4',
                     'FP1': 'Further Pure Mathematics 1',
                     'FP2': 'Further Pure Mathematics 2',
                     'FP3': 'Further Pure Mathematics 3',
                     'M1': 'Mechanics 1',
                     'M2': 'Mechanics 2',
                     'M3': 'Mechanics 3',
                     'S1': 'Statistics 1',
                     'S2': 'Statistics 2',
                     'S3': 'Statistics 3',
                     'D1': 'Decision Mathematics 1'}
    
    author = r'Mathematics Department'
    
    # read data from excel
    df = read_data(excel_file, unit_name)
    # create tex doc. get qp_doc and ms_doc
    tex = TEX_writer(unit_longname[unit_name], author)
    
    # read one question's information from data:
    # chapter, year, month, question_number
    for chapter in df.index:
        print('Chapter:', chapter)
        tex.create_chapter(chapter)
        qp_enum, ms_enum = tex.create_enum()
        for column in df.loc[[chapter]].columns:
            (year, month) = column # 2022, Jun
            if year > start_year:
                continue
            if year < end_year:
                continue
            question_numbers = df.loc[chapter][column] # 1, 3.b, 7.2, 11a
            if question_numbers == 'nan':
                continue
            question_numbers = [x.strip() for x in question_numbers.split(',')] # list
            for question_number in question_numbers:
                if question_number.split('.')[-1] == '0': # 5.0
                    question_number = question_number.split('.')[0]
                # transfer it to tex information: question_source, qp_path, ms_path
                question_source, qp_path, ms_path = get_information_for_tex(
                    unit_name, year, month, question_number)
                # add one question and one answer
                tex.add_one_question(qp_enum, question_source, qp_path)
                tex.add_one_answer(ms_enum, question_source, ms_path)
    
    # save tex or pdf
    # if subset: unit_name += ' subset'
    
    # tex.save_tex(unit_name)
    # print('Save tex successfully.')
    tex.save_pdf(unit_name)
    print('Save pdf successfully.')

