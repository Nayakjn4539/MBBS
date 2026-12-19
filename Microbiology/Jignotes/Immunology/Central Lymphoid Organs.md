---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 369
---

# Central Lymphoid Organs

### Central Lymphoid Organs (Primary Lymphoid Organs)

Central lymphoid organs are the major structures where precursor [[lymphocytes]] undergo proliferation, development, and maturation to become immunologically competent cells. In these primary sites, lymphocyte proliferation is *not* dependent on antigenic stimulation. 

After acquiring immunological capabilities, these lymphocytes migrate to [[peripheral lymphoid organs]] (like the [[spleen]] and [[lymph nodes]]), where they mount appropriate immune responses upon exposure to an [[antigen]].

**Examples of Central Lymphoid Organs:**
1. **Bone Marrow** (in mammals)
2. **[[Thymus]]**
3. **Bursa of Fabricius** (in birds)

> **Mnemonic:** **B** cells mature in the **B**one marrow (and **B**ursa of Fabricius in birds), while **T** cells mature in the **T**hymus.

---

### 1. Bone Marrow

The bone marrow is the primary site of origin for almost all blood cells. 
* **Hematopoiesis:** The process by which cellular components of blood are formed from pluripotent hematopoietic stem cells residing in the bone marrow.
* **B Cell Maturation:** It serves as the primary lymphoid organ for the development and maturation of [[B lymphocytes]] in humans and other mammals. 
* The maturation process of [[B cells]] within the bone marrow is strictly antigen-independent.

---

### 2. Thymus

The thymus is the major site for the proliferation and maturation of [[T lymphocytes]] (also known as thymocytes or [[T cells]]). 

#### Anatomical Structure
* The thymus consists of two lobes surrounded by a fibrous capsule. 
* Septa (trabeculae) arise from the capsule and divide the thymus into smaller lobules.
* Each lobule is differentiated into two distinct zones: an outer cortex and an inner medulla.

> [!warning] Diagram Alert
> Cross-section of a thymic lobule showing the dense outer cortex with nurse cells and the sparse inner medulla containing Hassall's corpuscles

#### Comparison of Thymic Cortex and Medulla

| Feature | Thymic Cortex | Thymic Medulla |
| :--- | :--- | :--- |
| **Cellular Density** | Densely populated | Sparsely populated |
| **Thymocytes** | Immature and numerous | Relatively mature and fewer in number |
| **Epithelial Cells** | Cortical epithelial cells | Medullary epithelial cells |
| **Specialized Structures/Cells** | **Nurse cells**: Specialized epithelial cells with long membrane extensions that surround many thymocytes. | **Hassall's corpuscles**: Concentric layers of degenerating epithelial cells.<br>**Interdigitating dendritic cells** |

#### Functions of the Thymus
* **T Cell Education:** The thymus confers immunological competence on T lymphocytes during their stay in the organ. During maturation, they acquire specific surface antigens (such as Thy antigens and CD molecules).
* **Negative Selection:** The majority (about 99%) of proliferating lymphocytes die in the thymus via [[apoptosis]] because they are self-reacting. Only about 1% survive and migrate to [[Primary and Secondary Lymphoid Organs#Secondary Lymphoid Organs|secondary lymphoid organs]] through the blood and lymphatics.
* **Hormone Secretion:** The thymic epithelial cells produce several thymic hormones believed to attract precursor T cells from the bone marrow. These include:
  * **Thymulin**
  * **Thymopoietin**
  * **[[Thymosin]]**

#### Clinical Significance of Thymic Defects
A congenital absence or extreme hypoplasia of the thymus leads to a severe deficiency in [[Cell Mediated Immunity]] (CMI) because T cells fail to mature.
* **In Humans:** Known as **[[DiGeorge syndrome]]** (Thymic hypoplasia).
* **In Mice:** Known as **Nude mice** (mice born with a congenital absence of the thymus).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
