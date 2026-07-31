%global tl_name setbuilder
%global tl_revision 79820

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2.0
Release:	%{tl_revision}.1
Summary:	Mathematical sets with correctly scaled braces and separator
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/setbuilder
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/setbuilder.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/setbuilder.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package provides a \set command for set-builder notation: \set{x \in
\mathbb{R} \given x^2 < 2}. The separator (a vertical bar, or a colon
with the colon option) is typeset with correct thin spaces, which
automatically vanish in sub- and superscripts. The starred form \set*
scales the braces and the separator together; \set[\Big] sets a fixed
size. A synonym=<name> package option defines the same command under a
different name, e.g. when \set is already taken by another package. The
package is based on mathtools.

