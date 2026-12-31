About cython-feedstock
======================

Feedstock license: [BSD-3-Clause](https://github.com/ramona-oss/f-feedstock/blob/main/LICENSE.txt)

Home: http://www.cython.org/

Package license: Apache-2.0

Summary: The Cython compiler for writing C extensions for the Python language

Development: https://github.com/cython/cython

Documentation: https://docs.cython.org

Cython is an optimising static compiler for both the Python programming
language and the extended Cython programming language. It makes writing C
extensions for Python as easy as Python itself.


Current build status
====================


<table><tr>
    <td>GitHub Actions</td>
    <td>
      <a href="https://github.com/ramona-oss/f-feedstock/actions/workflows/conda-build.yml">
        <img src="https://github.com/ramona-oss/f-feedstock/actions/workflows/conda-build.yml/badge.svg?event=push&branch=main">
      </a>
    </td>
  </tr>
</table>

Current release info
====================

| Name | Downloads | Version | Platforms |
| --- | --- | --- | --- |
| [![Conda Recipe](https://img.shields.io/badge/recipe-cython-green.svg)](https://anaconda.org/ramonaoptics/cython) | [![Conda Downloads](https://img.shields.io/conda/dn/ramonaoptics/cython.svg)](https://anaconda.org/ramonaoptics/cython) | [![Conda Version](https://img.shields.io/conda/vn/ramonaoptics/cython.svg)](https://anaconda.org/ramonaoptics/cython) | [![Conda Platforms](https://img.shields.io/conda/pn/ramonaoptics/cython.svg)](https://anaconda.org/ramonaoptics/cython) |

Installing cython
=================

Installing `cython` from the `ramonaoptics` channel can be achieved by adding `ramonaoptics` to your channels with:

```
conda config --add channels ramonaoptics
conda config --set channel_priority strict
```

How to use
----------

<details>
<summary>With conda</summary>

```
conda install cython
```

</details>

<details>
<summary>With mamba</summary>

```
mamba install cython
```

</details>

<details>
<summary>With pixi</summary>

```
# for adding to your local project
pixi add cython
# for installing globally
pixi global install cython
```

</details>

Search package versions
-----------------------

It is possible to list all of the versions of `cython` available on your platform:

<details>
<summary>With conda</summary>

```
conda search cython --channel ramonaoptics
```

</details>

<details>
<summary>With mamba</summary>

```
mamba search cython --channel ramonaoptics
```

</details>

<details>
<summary>With pixi</summary>

```
pixi search cython --channel ramonaoptics
```

</details>

<details>
<summary>With mamba repoquery, which may provide more information</summary>

```
# Search all versions available on your platform:
mamba repoquery search cython --channel ramonaoptics

# List packages depending on `cython`:
mamba repoquery whoneeds cython --channel ramonaoptics

# List dependencies of `cython`:
mamba repoquery depends cython --channel ramonaoptics
```

</details>




Updating cython-feedstock
=========================

If you would like to improve the cython recipe or build a new
package version, please fork this repository and submit a PR. Upon submission,
your changes will be run on the appropriate platforms to give the reviewer an
opportunity to confirm that the changes result in a successful build. Once
merged, the recipe will be re-built and uploaded automatically to the
`ramonaoptics` channel, whereupon the built conda packages will be available for
everybody to install and use from the `ramonaoptics` channel.
Note that all branches in the ramona-oss/cython-feedstock are
immediately built and any created packages are uploaded, so PRs should be based
on branches in forks, and branches in the main repository should only be used to
build distinct package versions.

In order to produce a uniquely identifiable distribution:
 * If the version of a package **is not** being increased, please add or increase
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string).
 * If the version of a package **is** being increased, please remember to return
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string)
   back to 0.

Feedstock Maintainers
=====================

* [@h-vetinari](https://github.com/h-vetinari/)
* [@isuruf](https://github.com/isuruf/)
* [@jakirkham](https://github.com/jakirkham/)
* [@msarahan](https://github.com/msarahan/)
* [@ocefpaf](https://github.com/ocefpaf/)
* [@scopatz](https://github.com/scopatz/)
* [@synapticarbors](https://github.com/synapticarbors/)

