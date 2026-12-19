---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 210
---

# Development of Tongue

### Embryological Development of the Tongue

**Timeline:** Development begins during the 4th week and completes by the 8th week of intrauterine life.
**Germ Layers Involved:**
*   **Mucosa (Epithelium)**: Endoderm of the foregut.
*   **Musculature**: Mesoderm of the occipital myotomes.
*   **Connective Tissue (Stroma)**: Local mesenchyme of the [[pharyngeal arches]].

#### Development of the Tongue Mucosa (Epithelium)
The mucosal covering of the tongue develops in the floor of the primitive pharynx, involving endodermal contributions from the first, third, and fourth pharyngeal arches.

**1. Anterior Two-Thirds (Oral Part)**
*   Originates from the first pharyngeal arch (also known as the mandibular arch).
*   Proliferating mesenchyme in the floor of the pharynx creates three distinct elevations:
    *   Two lateral lingual swellings.
    *   One median swelling called the tuberculum impar.
*   The two lateral lingual swellings rapidly enlarge, overgrow the tuberculum impar, and fuse together in the midline. 
*   The surface line of fusion between these two swellings is represented in the adult tongue by the midline median sulcus.

**2. Posterior One-Third (Pharyngeal Part)**
*   Originates primarily from the third pharyngeal arch.
*   A second large midline swelling appears caudal to the tuberculum impar, termed the hypobranchial eminence (or copula of His).
*   The hypobranchial eminence is formed by the mesoderm of the second, third, and fourth arches. It structurally divides into two components:
    *   *Cranial part*: Formed by the second and third arches.
    *   *Caudal part*: Formed by the fourth arch.
*   During development, the mesoderm of the third arch undergoes rapid growth, entirely overgrowing the second arch mesoderm and burying it below the surface (this is why the second arch does not contribute to the general mucosa of the adult tongue).
*   The third arch mesoderm fuses with the anterior two-thirds. The V-shaped junction line between them is marked by the sulcus terminalis. The foramen cecum sits exactly at the apex of this sulcus, representing the embryological site of origin of the thyroglossal duct.

**3. Posterior-most Part (Root of Tongue)**
*   Originates from the caudal part of the hypobranchial eminence, which corresponds to the fourth pharyngeal arch.
*   This region extends backward to contribute to the formation of the [[epiglottis]].

> [!warning] Diagram Alert
> floor of the primitive pharynx showing pharyngeal arches, lateral lingual swellings, tuberculum impar, and hypobranchial eminence

#### Development of Tongue Musculature
*   Unlike the mucosa, the muscles of the tongue **do not** originate from the pharyngeal arches.
*   They are derived from the migration of occipital myotomes (paraxial mesoderm) into the primitive floor of the mouth.
*   As these myotomes migrate, they carry their own nerve supply with them, which is the [[hypoglossal nerve]] (CN XII).
*   *Exception:* The palatoglossus muscle is derived from the mesenchyme of the sixth pharyngeal arch and is innervated by the cranial root of accessory nerve via the pharyngeal plexus.

#### Embryological Basis of Tongue Nerve Supply
The highly complex, dual sensory nerve supply of the adult tongue is a direct reflection of its multisegmental embryological origins.

| Part of Tongue | Embryological Origin | General Sensation | Special Sensation (Taste) |
| :--- | :--- | :--- | :--- |
| **Anterior 2/3rd** | First pharyngeal arch | [[Lingual nerve]] (CN V3) | Chorda tympani (CN VII)* |
| **Posterior 1/3rd** | Third pharyngeal arch | [[Glossopharyngeal nerve]] (CN IX) | Glossopharyngeal nerve (CN IX) |
| **Posterior-most part** | Fourth pharyngeal arch | Internal laryngeal nerve (CN X) | Internal laryngeal nerve (CN X) |

*\*Note on Taste Buds & 2nd Arch:* While the 2nd arch mesoderm is buried, its pre-trematic nerve (the chorda tympani) innervates the taste buds in the anterior two-thirds. Additionally, the circumvallate papillae migrate forward from the posterior one-third (third arch origin) to lie just anterior to the sulcus terminalis; hence, their taste buds retain innervation by the glossopharyngeal nerve.

> **Mnemonic for Tongue Innervation (Arches 1, 3, 4):**
> **L**ittle **C**hildren **G**ulp **V**eggies!
> **L**ingual nerve (1st arch - general)
> **C**horda tympani (2nd arch contribution - taste)
> **G**lossopharyngeal nerve (3rd arch - general & taste)
> **V**agus nerve (4th arch - general & taste)

#### Congenital Anomalies of the Tongue
*   **[[Ankyloglossia]] (Tongue-tie):** The apical part of the tongue is rigidly anchored to the floor of the mouth by an excessively short, thickened, or anteriorly displaced frenulum. This restricts mobility and can interfere with breastfeeding and speech articulation.
*   **Bifid tongue (Cleft tongue):** Occurs due to the incomplete midline fusion of the two lateral lingual swellings.
*   **[[Macroglossia]]:** An unusually large tongue, resulting from generalized muscular hypertrophy or lymphatic anomalies; frequently associated with genetic disorders like [[Down syndrome]].
*   **Microglossia / Aglossia:** An abnormally small or completely absent tongue (rare conditions linked to arch agenesis).
*   **Lingual thyroid:** Failure of the [[thyroid gland]] to descend normally into the neck results in an ectopic nodule of functional thyroid tissue remaining embedded at the base of the tongue (near the foramen cecum).
*   **Rhomboid glossitis (Median Rhomboid Glossitis):** Presents as a smooth, red, rhomboid-shaped zone completely devoid of papillae, located immediately anterior to the foramen cecum. It is historically believed to be caused by the failure of the lateral lingual swellings to completely cover the tuberculum impar during development.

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
