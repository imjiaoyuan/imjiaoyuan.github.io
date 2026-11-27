---
title: Projects
---

## Software

Some open-source software I develop and maintain.

- **yak**[rust]: A terminal coding harness in a single Rust binary — a REPL-style chat session with steering, tools, sub-agents and MCP as extensions, per-tool approval policies, a searchable conversation store, and multimodal in/out. ［[blog](/60kw6/), [github](https://github.com/imjiaoyuan/yak), [pages](https://jiaoyuan.org/yak/), [aur](https://aur.archlinux.org/packages/rust-yak-bin)］
- **jsrc**[python]: A bioinformatics CLI spanning sequence extraction, genome statistics, phylogeny and gene regulatory network analysis, with lazy-loaded modules and a built-in plotting toolkit. ［[blog](/4kcd2/), [github](https://github.com/imjiaoyuan/jsrc), [pypi](https://pypi.org/project/jsrc/), [aur](https://aur.archlinux.org/packages/jsrc)］
- **jkey**[python]: A pure-Python vault that fuses a password manager with a TOTP authenticator: import 2FA straight from QR images, encrypt any file, all under AES-256-CBC + HMAC-SHA256 with a 5-minute session cache. ［[blog](/7re93/), [github](https://github.com/imjiaoyuan/jkey), [pypi](https://pypi.org/project/jkey/), [aur](https://aur.archlinux.org/packages/jkey)］
- **bioinformatics-mcp**[python]: Independent MCP servers for bioinformatics data services — install once, connect any MCP client, and call ~360 read-only tools across 74 providers. ［[github](https://github.com/imjiaoyuan/bioinformatics-mcp), [aur](https://aur.archlinux.org/packages/bioinformatics-mcp)］
- **poreckit**[rust]: A Hi-C / Micro-C / Pore-C toolkit: a Rust core reads .hic/.mcool/.pairs containers and assembles normalized contact matrices, with Python, CLI and GUI front-ends for publication-ready figures. ［[github](https://github.com/imjiaoyuan/poreckit)］
- **blog**[python]: A zero-dependency static site generator (~1.4k lines, stdlib only) with CRC24 short-hash URLs, KaTeX math, and no-JS-by-default rendering. ［[blog](/5xbok/), [github](https://github.com/imjiaoyuan/imjiaoyuan.github.io)］

## AUR Packages

The Arch User Repository (AUR) is a community-driven collection of PKGBUILD recipes that makepkg builds and pacman installs. Arch's low barrier to contribution has let me package a number of tools and libraries the official repos don't carry.

Packages I maintain:

- [wgsim](https://aur.archlinux.org/packages/wgsim): Small tool for simulating sequence reads from a reference genome
- [unikmer-bin](https://aur.archlinux.org/packages/unikmer-bin): Versatile toolkit for nucleotide k-mers with taxonomic information
- [unikmer](https://aur.archlinux.org/packages/unikmer): Versatile toolkit for nucleotide k-mers with taxonomic information
- [taxonkit-bin](https://aur.archlinux.org/packages/taxonkit-bin): Cross-platform and efficient toolkit for rapid taxonomic operations on BARCODE, ASV, OTU or any biological sequences with taxonomy annotation
- [taxonkit](https://aur.archlinux.org/packages/taxonkit): Cross-platform and efficient toolkit for rapid taxonomic operations on BARCODE, ASV, OTU or any biological sequences with taxonomy annotation
- [tabtk](https://aur.archlinux.org/packages/tabtk): Toolkit for processing tab-delimited files
- [table2asn](https://aur.archlinux.org/packages/table2asn): NCBI tool that converts 5-column feature tables into ASN.1 for GenBank submission (successor to tbl2asn)
- [strdust-bin](https://aur.archlinux.org/packages/strdust-bin): Tandem repeat genotyper for long reads
- [srf](https://aur.archlinux.org/packages/srf): Satellite repeat finder for long DNA sequences
- [snp-dists](https://aur.archlinux.org/packages/snp-dists): Pairwise SNP distance matrix from a FASTA multiple sequence alignment
- [seqtk](https://aur.archlinux.org/packages/seqtk): Toolkit for processing sequences in FASTA/Q formats
- [seqkit-bin](https://aur.archlinux.org/packages/seqkit-bin): Cross-platform and ultrafast toolkit for FASTA/Q file manipulation in Golang
- [seqkit](https://aur.archlinux.org/packages/seqkit): Cross-platform and ultrafast toolkit for FASTA/Q file manipulation in Golang
- [sdust](https://aur.archlinux.org/packages/sdust): Symmetric DUST for finding low-complexity regions in DNA sequences
- [rust-yak-bin](https://aur.archlinux.org/packages/rust-yak-bin): A plugin-based harness for LLMs in Rust
- [rust-yak](https://aur.archlinux.org/packages/rust-yak): A plugin-based harness for LLMs in Rust
- [ropebwt3](https://aur.archlinux.org/packages/ropebwt3): BWT construction and search for highly repetitive genomes
- [rmaxcut](https://aur.archlinux.org/packages/rmaxcut): Find approximate max-cuts in a large graph
- [repaq](https://aur.archlinux.org/packages/repaq): Fast lossless FASTQ compressor with ultra-high compression ratio
- [rclone-sync-timer](https://aur.archlinux.org/packages/rclone-sync-timer): systemd user units to periodically sync rclone remotes to local directories
- [raxml-ng-bin](https://aur.archlinux.org/packages/raxml-ng-bin): Phylogenetic tree inference tool which uses maximum-likelihood (ML) optimality criterion
- [psmc](https://aur.archlinux.org/packages/psmc): Implementation of the Pairwise Sequentially Markovian Coalescent model
- [pre-pe](https://aur.archlinux.org/packages/pre-pe): Preprocessing of paired-end reads from experiment-specific protocols
- [polypolish-bin](https://aur.archlinux.org/packages/polypolish-bin): Short-read polishing tool for bacterial genome assemblies
- [plink2-bin](https://aur.archlinux.org/packages/plink2-bin): Whole-genome association analysis toolset for large-scale variant data
- [phycfg](https://aur.archlinux.org/packages/phycfg): Model rooted phylogenetic trees with stochastic context-free grammar
- [partig](https://aur.archlinux.org/packages/partig): Experimental tool to estimate the similarity between all pairs of contigs
- [paml-bin](https://aur.archlinux.org/packages/paml-bin): Phylogenetic analysis by maximum likelihood
- [paml](https://aur.archlinux.org/packages/paml): Phylogenetic analysis by maximum likelihood
- [orffinder](https://aur.archlinux.org/packages/orffinder): NCBI ORFfinder: finds Open Reading Frames (ORFs) in a query sequence
- [oarfish-bin](https://aur.archlinux.org/packages/oarfish-bin): Suite of tools for working with long-read transcriptome data (RNA-seq) from PacBio and Oxford Nanopore
- [naivepca](https://aur.archlinux.org/packages/naivepca): Naive PCA for genotype data
- [mutscan](https://aur.archlinux.org/packages/mutscan): Detect and visualize target mutations by scanning FastQ files directly
- [modkit-bin](https://aur.archlinux.org/packages/modkit-bin): Bioinformatics tool for working with modified bases in BAM/CRAM files
- [mmseqs2-bin](https://aur.archlinux.org/packages/mmseqs2-bin): Ultra fast and sensitive sequence search and clustering suite
- [miniwfa](https://aur.archlinux.org/packages/miniwfa): WaveFront Alignment algorithm with dual gap penalty for long diverged sequences
- [minisplice](https://aur.archlinux.org/packages/minisplice): Splice site scoring with a deep-learning model
- [miniprot](https://aur.archlinux.org/packages/miniprot): Protein-to-genome aligner with high splicing (intron) accuracy
- [minipileup](https://aur.archlinux.org/packages/minipileup): Simple pileup-based variant caller
- [minigraph](https://aur.archlinux.org/packages/minigraph): Pangenome graph construction and sequence-to-graph alignment tool
- [metabuli-bin](https://aur.archlinux.org/packages/metabuli-bin): Specific and sensitive metagenomic classification via joint amino acid and DNA k-mer analysis
- [metabuli](https://aur.archlinux.org/packages/metabuli): Specific and sensitive metagenomic classification via joint amino acid and DNA k-mer analysis
- [mdust](https://aur.archlinux.org/packages/mdust): Masks low-complexity regions and finds duplicated segments in FASTA sequences
- [magmax-bin](https://aur.archlinux.org/packages/magmax-bin): Enhance genome recovery across metagenomic assemblies, from dereplication to enrichment
- [magmax](https://aur.archlinux.org/packages/magmax): Enhance genome recovery across metagenomic assemblies, from dereplication to enrichment
- [magicblast](https://aur.archlinux.org/packages/magicblast): NCBI MagicBLAST: maps next-generation RNA/DNA reads to a genome or transcriptome
- [longdust](https://aur.archlinux.org/packages/longdust): Finder of long tandem repeats and low-complexity regions in DNA
- [lexicmap-bin](https://aur.archlinux.org/packages/lexicmap-bin): Efficient sequence alignment against millions of prokaryotic and viral genomes
- [lexicmap](https://aur.archlinux.org/packages/lexicmap): Efficient sequence alignment against millions of prokaryotic and viral genomes
- [ksw2](https://aur.archlinux.org/packages/ksw2): Alignment library for DNA/RNA sequences under affine gap cost
- [kmer-map](https://aur.archlinux.org/packages/kmer-map): Find locations of k-mers in a genome for k<32
- [k8-bin](https://aur.archlinux.org/packages/k8-bin): Javascript shell based on V8
- [jsrc](https://aur.archlinux.org/packages/jsrc): Python library for bioinformatics and scientific computing
- [jkey](https://aur.archlinux.org/packages/jkey): Python library for password management and TOTP verification
- [jcvi](https://aur.archlinux.org/packages/jcvi): Python utility libraries on genome assembly, annotation and comparative genomics
- [iqtree-bin](https://aur.archlinux.org/packages/iqtree-bin): Efficient phylogenomic software by maximum likelihood
- [igblast](https://aur.archlinux.org/packages/igblast): NCBI IgBLAST: immunoglobulin and T-cell receptor sequence annotation
- [htsbox](https://aur.archlinux.org/packages/htsbox): Powerful toolset for processing BAM files and a test bed for htslib
- [hickit](https://aur.archlinux.org/packages/hickit): TAD calling, phase imputation and 3D modelling for diploid single-cell Hi-C
- [gffio](https://aur.archlinux.org/packages/gffio): GFF/GTF reader and writer
- [gfatools](https://aur.archlinux.org/packages/gfatools): Tools for manipulating sequence graphs in the GFA and rGFA formats
- [genefuse](https://aur.archlinux.org/packages/genefuse): Gene fusion detection and visualization from raw FastQ files
- [gencore](https://aur.archlinux.org/packages/gencore): Generate duplex/single consensus reads to reduce sequencing noise
- [foldseek-bin](https://aur.archlinux.org/packages/foldseek-bin): Fast and sensitive comparison of large protein structure sets
- [foldseek](https://aur.archlinux.org/packages/foldseek): Fast and sensitive comparison of large protein structure sets
- [foldmason-bin](https://aur.archlinux.org/packages/foldmason-bin): Multiple protein structure alignment at scale
- [folddisco-bin](https://aur.archlinux.org/packages/folddisco-bin): Fast indexing and search of discontinuous motifs in protein structures
- [foldcomp-bin](https://aur.archlinux.org/packages/foldcomp-bin): Compress and index protein structures with torsion angles
- [foldcomp](https://aur.archlinux.org/packages/foldcomp): Compress and index protein structures with torsion angles
- [fibertools-rs-bin](https://aur.archlinux.org/packages/fibertools-rs-bin): Fiber-seq toolkit for creating and interacting with Fiber-seq BAM files
- [fibertools-rs](https://aur.archlinux.org/packages/fibertools-rs): Fiber-seq toolkit for creating and interacting with Fiber-seq BAM files
- [fermikit](https://aur.archlinux.org/packages/fermikit): De novo assembly based variant calling pipeline for Illumina short reads
- [fastv](https://aur.archlinux.org/packages/fastv): Ultra-fast tool for identifying anomic microbes from sequencing data
- [fastplong](https://aur.archlinux.org/packages/fastplong): Ultra-fast preprocessing and quality control for long-read sequencing data
- [fastarg](https://aur.archlinux.org/packages/fastarg): Fast heuristic construction of ancestral recombination graphs
- [etrf](https://aur.archlinux.org/packages/etrf): Exact tandem repeat finder
- [editdist-u85](https://aur.archlinux.org/packages/editdist-u85): Fast implementation of Ukkonen's O(ND) algorithm for computing edit distance
- [dna-nn](https://aur.archlinux.org/packages/dna-nn): Deep-learning models for annotating satellite DNA in long assemblies
- [dipcall](https://aur.archlinux.org/packages/dipcall): Reference-based variant calling pipeline for diploid assemblies
- [deeptools](https://aur.archlinux.org/packages/deeptools): Tools to process and analyze deep sequencing data (ChIP-seq, ATAC-seq, RNA-seq, etc.)
- [ctty](https://aur.archlinux.org/packages/ctty): Lightweight all-in-one TUI connection manager for SSH, serial, SFTP, telnet and FTP
- [cgranges](https://aur.archlinux.org/packages/cgranges): Fast interval overlap queries on genomic intervals
- [cgmlst-dists](https://aur.archlinux.org/packages/cgmlst-dists): Pairwise Hamming distance matrix from cgMLST allele call tables
- [bgt](https://aur.archlinux.org/packages/bgt): Flexible genotype query among 30,000+ whole-genome samples
- [bedtk](https://aur.archlinux.org/packages/bedtk): Simple toolkit for processing BED files
- [badclip](https://aur.archlinux.org/packages/badclip): Extract breakends and structural-variant signals from long-read alignments
- [autocycler-bin](https://aur.archlinux.org/packages/autocycler-bin): Tool for combining multiple long-read assemblies into a consensus

Packages I co-maintain (with [aminvakil](https://aur.archlinux.org/account/aminvakil) and [deons](https://aur.archlinux.org/account/deons)):

- [pi](https://aur.archlinux.org/packages/pi): AI coding agent for the terminal — minimal, extensible and optimized for tool use
