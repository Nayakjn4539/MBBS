---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 616
---

# Peutz Jeghers syndrome

### Peutz-Jeghers Syndrome

Peutz-Jeghers syndrome is a rare, inherited condition characterized by the development of multiple [[Hamartomatous Polyps - Juvenile#Hamartomatous Polyps|hamartomatous polyps]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and distinctive mucocutaneous pigmentation.

#### Genetics and Demographics
*   **Inheritance:** Follows an autosomal dominant inheritance pattern.
*   **Genetic Defect:** Caused by a mutation in the STK11 gene (also known as LKB1).
*   **Age of Presentation:** Typically manifests in younger individuals, usually between 10 to 20 years of age.

#### Clinical Features
*   **Intestinal Polyposis:** Patients develop multiple hamartomatous polyps. The most common and preferred site of involvement is the jejunum of the small intestine.
*   **Mucocutaneous Pigmentation:** The classic and most common physical sign is perioral melanosis, which presents as dark blue to brown hyperpigmented macules around the lips, mouth, face, and occasionally genitalia.

> [!warning] Diagram Alert
> Illustration showing the classic perioral melanosis (freckle-like spots around the lips) alongside a gross view of multiple pedunculated intestinal polyps

#### Morphological Features
**Gross Pathology:**
*   The polyps are of variable sizes but are characteristically large, multiple, and pedunculated.
*   They are predominantly found in the small intestine.

**Microscopic Pathology:**
*   **Hallmark Pattern:** The defining histological feature is the prominent tree-like branching of the muscularis mucosae into the core of the polyp. 
*   **Christmas Tree Appearance:** This arborizing pattern of smooth muscle within the polyp core classically resembles a "Christmas tree".
*   **Epithelium:** The polyp is lined by normal-appearing [[Simple diffusion|epithelial cells]].
*   **Glands:** The mucosal glands within the polyp may exhibit [[hyperplasia]] and cystic change.

> [!warning] Diagram Alert
> Microscopic drawing of a Peutz-Jeghers polyp highlighting the "Christmas tree" arborizing smooth muscle core (muscularis mucosae) covered by normal glandular epithelium

#### Malignant Potential and Complications
*   **Polyp Progression:** The Peutz-Jeghers polyps themselves are non-neoplastic hamartomas and generally **do not** undergo malignant transformation unless a coexistent adenoma is present.
*   **Systemic Cancer Risk:** Despite the benign nature of the polyps, patients with Peutz-Jeghers syndrome have a significantly elevated risk for developing malignancies in various organs, including:
    *   Colon cancer
    *   [[Pancreatic carcinoma]]
    *   [[Breast cancer]]
    *   [[Cancer Epidemiology\|Lung cancer]]
    *   [[Ovarian cancer]]
    *   Uterine cancer
    *   Thyroid cancer

#### Quick Summary Table

| Feature | Characteristic |
| :--- | :--- |
| **Type of Polyp** | Hamartomatous polyps |
| **Genetic Mutation** | STK11 gene |
| **Inheritance** | [[Autosomal dominant]] |
| **Most Common Site** | Jejunum (Small intestine) |
| **Classic Clinical Sign** | Perioral melanosis |
| **Microscopic Hallmark** | Arborizing smooth muscle (Christmas tree appearance) |

#### 🧠 Mnemonic to Remember Peutz-Jeghers Syndrome
Remember the word **PEUTZ**:
*   **P**erioral pigmentation (perioral melanosis)
*   **E**xtraintestinal cancers (high risk for breast cancer, pancreatic carcinoma, lung cancer, etc.)
*   **U**nder 20 years of age (typically presents between 10-20 years)
*   **T**ree-like branching of muscularis mucosae (Christmas tree appearance)
*   **Z**ero malignant potential for the polyps themselves (but associated with a mutated STK11 gene)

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
