---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 209
---

# Hair Shaft Abnormalities

### General Evaluation of Hair Shaft Defects

The clinical and microscopic evaluation of hair shaft abnormalities is critical for diagnosing various genetic and acquired hair disorders. 

*   **Diagnostic Techniques:**
    *   **Shelley Method:** A practical technique involving the placement of a piece of double-stick tape on a microscope slide and aligning 5-cm segments of [[hair]] in parallel across it for easy visualization.
    *   **Dermoscopy:** Highly useful for assessing in-vivo hair morphology.
    *   **Microscopy:** Specimens are best examined under a dissecting microscope or using polarized light.
    *   **Advanced Imaging:** Gold coating and scanning electron microscopy (SEM) provide definitive ultrastructural details of the hair shaft.
    *   *Note:* Hairs from multiple body sites may need to be sampled, as scalp hair can occasionally remain normal while other sites (like eyebrow hair) demonstrate the characteristic defect.

---

### Menkes Syndrome (Steely/Kinky Hair Syndrome)

Menkes syndrome is a rare, severe, and typically fatal neurodegenerative disorder characterized by distinct hair shaft abnormalities and systemic complications resulting from profound [[Copper#Copper Deficiency|copper deficiency]].

#### Genetics and Pathogenesis
*   **Inheritance:** X-linked recessive inheritance (predominantly affects males).
*   **Genetic Defect:** Mutations in the ATP7A gene.
*   **Pathophysiology:** The gene encodes a trans-Golgi membrane-bound copper-transporting P-type ATPase. A defect in this protein blocks the export of dietary [[copper]] from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], leading to profound systemic copper deficiency and dysfunction of copper-dependent enzymes.

#### Clinical Features
**1. Cutaneous and Hair Manifestations:**
*   **Steely Hair:** The hair becomes wiry, sparse, fragile, and is twisted about its long axis. It resembles "steel wool".
*   **Color Change:** A characteristic ivory color of the hair typically appears between 1 and 5 months of age.
*   **Hair Shaft Defects:** The most common structural defects observed under microscopy include:
    *   **Pili torti** (hair twisted on its own axis)
    *   **[[Hair Shaft Abnormalities#Trichorrhexis Nodosa|Trichorrhexis nodosa]]** (node-like swellings/fractures)
    *   **Monilethrix** (beaded hair)
*   **Facies:** Patients characteristically have pale skin, a pudgy face, and an exaggerated "Cupid's bow" configuration of the upper lip.

**2. Systemic Manifestations:**
*   **Neurological:** Drowsiness, lethargy, convulsive seizures, severe neurologic deterioration, and periodic [[hypothermia]]. Death usually occurs at an early age.
*   **Skeletal:** [[Osteoporosis]] is a common finding.
*   **Other:** Various dental and ocular abnormalities.

**Variant:** The occipital horn syndrome (formerly classified as type IX [[Ehlers-Danlos syndrome]]) is an allelic, milder variant of Menkes syndrome presenting primarily as a connective tissue disorder.

#### Diagnosis and Investigations
Laboratory screening is essential, although levels can fluctuate in the early weeks of life.

| **Investigation** | **Characteristic Findings in Menkes Syndrome** |
| :--- | :--- |
| **Serum copper** | Markedly decreased |
| **Serum ceruloplasmin** | Markedly decreased |
| **Catecholamine ratio** | Elevated dopa, dihydrophenylacetic acid, and [[Dopamine Precursor - Levodopa\|dopamine]]; Decreased dihydroxyphenylglycol |
| **Cultured [[Scleroderma\|fibroblasts]]** | Abnormal copper egress studies |

*Mnemonic for Menkes Syndrome:* **COPPER**
*   **C**onvulsions / Central nervous system deterioration
*   **O**steoporosis / Occipital horn syndrome (mild variant)
*   **P**ili torti (twisted, steely hair) / Pudgy face
*   **P**igmentation lost (ivory-colored hair)
*   **E**xaggerated Cupid's bow
*   **R**ecessive (X-linked) / Reduced copper & ceruloplasmin

---

### Trichorrhexis Nodosa

Trichorrhexis nodosa is a structural defect of the hair shaft characterized by focal node-like swellings where the hair splinters and easily breaks. It is the most common congenital or acquired hair shaft abnormality resulting in fragile hair.

#### Morphology
*   **Macroscopic:** Small, whitish nodes or specks are visible along the hair shaft. The hair breaks easily, resulting in varying lengths of stubble and patchy [[Alopecia Areata|alopecia]].
*   **Microscopic:** The hair shaft exhibits focal fracturing with the cortical fibers splaying outwards. It is classically described as resembling two brooms thrust together or having a **paintbrush-like end** at the fracture site.

> [!warning] Diagram Alert
> Scanning electron micrograph showing a fractured hair shaft with splayed cortical fibers creating a characteristic paintbrush-like end, typical of trichorrhexis nodosa

#### Etiology and Associations
While frequently caused by physical or chemical trauma (acquired), it is also a hallmark of several underlying genetic and metabolic conditions:
*   **Menkes syndrome** (alongside pili torti and monilethrix).
*   **Biotinidase deficiency:** A metabolic disorder that can present with alopecia, [[seborrheic dermatitis]]-like rash, and neurological damage.
*   **Adrenoleukodystrophy (Schilder's Disease):** An X-linked disorder where patients may present with sparse hair exhibiting trichorrhexis nodosa-like features alongside adrenocortical insufficiency and demyelination.

#### Differentiating Hair Shaft Defects

| **Hair Defect** | **Microscopic Appearance** | **Primary Associations** |
| :--- | :--- | :--- |
| **Trichorrhexis nodosa** | Paintbrush-like ends, focal splaying of cortical fibers | Trauma, Menkes syndrome, Biotinidase deficiency |
| **Pili torti** | Hair shaft twisted 180 degrees on its own axis | Menkes syndrome, Björnstad syndrome |
| **Monilethrix** | Elliptical nodes separated by narrowed internodes (beaded hair) | Autosomal dominant inheritance, occasionally Menkes syndrome |
| **Trichorrhexis invaginata** | Bamboo hair (ball-and-socket intussusception) | Netherton syndrome |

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
