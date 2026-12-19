---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 503
---

# Ectodermal Dysplasias

**Definition and Overview**
Ectodermal dysplasias comprise a large, heterogeneous group of inherited disorders that are characterized by defects in the development of two or more tissues derived from the embryonic ectoderm. The condition manifests wholly or in part in the skin, mucous membranes, [[hair]], and [[Nail#Nails|nails]]. 

**Classification**
The disorders are broadly classified based on two main parameters:
1. **Inheritance Patterns:** [[Autosomal dominant]] (AD), [[Autosomal recessive]] (AR), and X-linked recessive (XLR).
2. **Structures Involved:** Principally affecting the hair, teeth, nails, and sweat glands.

> [!warning] Diagram Alert
> Flowchart classifying Ectodermal Dysplasias based on inheritance patterns and structures involved, highlighting the contrast between Anhidrotic and Hidrotic types

> **Mnemonic for affected structures:** 
> Remember the acronym **THiNS** to recall the primary tissues involved:
> **T** - Teeth
> **H** - Hair
> **N** - Nails
> **S** - Sweat glands

---

#### Major Clinical Variants

The two most prominent clinical syndromes in this group are Anhidrotic Ectodermal Hypoplasia (also known as Hypohidrotic Ectodermal Dysplasia) and Hidrotic Ectodermal Dysplasia. 

##### 1. Anhidrotic Ectodermal Hypoplasia
This is the most common variant, predominantly affecting males due to its inheritance pattern. 

*   **Inheritance:** Inherited in an X-linked recessive (XLR) manner.
*   **Cutaneous and Appendage Features:**
    *   **Sweat Glands:** Presence of only a few sweat glands leads to marked hypohidrosis (reduced sweating). This causes severe intolerance to heat and recurrent episodes of high fever.
    *   **Hair:** Hairs are characteristically sparse, light-colored, brittle, and slow-growing.
    *   **Nails:** May present with absent nails or nail dystrophy.
*   **Craniofacial and Dental Features:** 
    *   **Facies:** Distinctive facial appearance featuring a prominent forehead, thick lips, and a flat nose. 
    *   **Periorbital Region:** Associated with thin, wrinkled, dark-colored periorbital skin.
    *   **Teeth:** May be completely absent (anodontia) or erupt as peg-shaped teeth. Dentition may also show elongated pulp chambers with short blunt roots.

**Management of Anhidrotic Ectodermal Hypoplasia**
There is no specific curative treatment available, so management relies on symptomatic care to improve the patient's quality of life.
*   **Temperature Regulation:** Maintenance of a cool ambient temperature is critical. Episodes of fever must be managed actively with tepid sponging.
*   **Ocular Care:** Frequent use of artificial tears is necessary to prevent drying of the eyes.
*   **Dental Care:** Early dental restoration and dentures are often required to maintain function and aesthetics.

##### 2. Hidrotic Ectodermal Dysplasia (Clouston Syndrome)
This variant differs significantly from the anhidrotic type, primarily because the sweat glands and teeth function normally.

*   **Inheritance:** Inherited as an autosomal dominant disorder.
*   **Clinical Features:**
    *   **Hair:** Patients present with patchy alopecia and sparse, wiry hair.
    *   **Skin:** Characterized by progressive palmar and plantar hyperkeratosis (thickening of the skin on palms and soles).
    *   **Nails:** Demonstrates severely dystrophic nails.
    *   **Sparing:** Sweating mechanisms and teeth remain entirely normal, distinguishing it from the hypohidrotic forms.

---

### Comparison Table: Anhidrotic vs. Hidrotic Ectodermal Dysplasia

| Feature | Anhidrotic Ectodermal Hypoplasia | Hidrotic Ectodermal Dysplasia (Clouston Syndrome) |
| :--- | :--- | :--- |
| **Inheritance** | X-linked recessive (XLR) | Autosomal dominant (AD) |
| **Sweating** | Markedly reduced (hypohidrosis) with heat intolerance | Normal |
| **Dentition** | Absent or peg-shaped teeth | Normal |
| **Hair** | Sparse, light-colored, brittle | Patchy alopecia, sparse wiry hair |
| **Nails** | Absent or variable | Progressive dystrophic nails |
| **Associated Features** | Prominent forehead, thick lips, wrinkled/dark periorbital skin | Progressive palmar and plantar hyperkeratosis |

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
