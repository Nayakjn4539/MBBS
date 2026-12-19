---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 277
---

# Listeriosis

**Listeriosis** is a severe systemic and food-borne infection caused by **[[Listeria monocytogenes]]**, a facultative intracellular gram-positive bacillus. It primarily poses a life-threatening risk to vulnerable populations, including neonates, pregnant women, the elderly, and immunocompromised individuals. 

#### Etiology and Transmission
*   **Causative Agent**: *Listeria monocytogenes*.
*   **Source of Infection**: Most outbreaks are associated with the ingestion of contaminated dairy products (e.g., unpasteurized milk, soft cheeses) and processed fruits and vegetables.

#### Pathogenesis 
*L. monocytogenes* employs a fascinating and highly specialized mechanism to invade, survive, and spread within host tissues while evading the humoral immune system.

1.  **Cellular Entry**: The bacteria bind to specific receptors on host [[Simple diffusion|epithelial cells]] and [[macrophages]] and are internalized via [[Phagocytosis\|phagocytosis]].
2.  **Phagolysosomal Escape**: To avoid destruction, the bacteria secrete **listeriolysin O** (a pore-forming protein) and two [[phospholipases]]. These virulence factors lyse the membrane of the phagolysosome, allowing the bacteria to escape into the host cell [[cytoplasm]]. *Listeriolysin O also induces the rounding and shrinking of [[mitochondria]], damages lysosomal membranes, and inhibits the [[endoplasmic reticulum]]*.
3.  **Intracellular Movement and Cell-to-Cell Spread**: Once free in the cytoplasm, the bacterial surface protein **Act A** binds to the host's **Arp2/3 complex** (an actin-nucleating complex). This induces rapid actin polymerization, generating physical force that propels the bacteria directly into adjacent, uninfected host cells, allowing it to evade extracellular [[antibodies]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of listeria monocytogenes including cellular entry, phagolysosome escape via listeriolysin o, and actin-driven intercellular spread via act a

#### Host Immune Response
*   Resting macrophages cannot independently kill the intracellular bacteria.
*   An effective host response relies entirely on **[[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]**.
*   Early in infection, interferon-gamma (IFN-γ) produced by NK cells activates macrophages.
*   In chronic or established infections, Th1 cells and **CD8+ T cells** sustain the immune response. Consequently, patients with defects in cell-mediated immunity (e.g., reduced CD4+ T cells) are at a significantly increased risk for severe listeriosis.

#### Clinical and Pathological Presentations

| Patient Population | Typical Clinical Presentation | Key Pathological Features |
| :--- | :--- | :--- |
| **Healthy Adults** | Usually mild gastroenteritis | Often self-limiting; intense inflammatory response is usually well-controlled. |
| **Neonates (Early-onset / Transplacental)** | [[Neonatal sepsis]], Granulomatosis infantiseptica | Listerial abscesses found in the placenta. Infants present with a characteristic papular red rash over the extremities. A smear of the meconium will reveal [[Bacterial Classification#Gram-Positive Bacilli\|gram-positive bacilli]]. |
| **Immunosuppressed / Elderly** | [[Acute Bacterial Meningitis\|Bacterial meningitis]], disseminated abscesses | High risk of meningoencephalitis. Focal abscesses alternating with grayish or yellow nodules representing necrotic amorphous tissue debris in the [[Anantomical development of lungs\|lungs]], liver, [[spleen]], and [[lymph nodes]]. |

#### Morphology 
The histopathological features vary based on the chronicity of the infection and the patient's immune status:
*   **Acute Infections**: *L. monocytogenes* classically evokes an **exudative pattern of inflammation** characterized by an abundance of [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Listeria Meningitis**: Macroscopically and microscopically indistinguishable from meningitis caused by other pyogenic bacteria. The identification of gram-positive bacilli within the [[cerebrospinal fluid]] (CSF) is virtually diagnostic.
*   **Disseminated Disease**: Forms focal [[abscesses]] accompanied by grayish/yellow nodules of necrotic tissue debris across multiple organs.
*   **Chronic Lesions**: In infections of longer duration, macrophages become heavily predominant, but true, well-formed **granulomas** are notably rare.

> **Mnemonic for Listeria Pathogenesis and Features: L-I-S-T-E-R-I-A**
> **L** - **Listeriolysin O** (pore-forming escape protein)
> **I** - **Intracellular** (facultative intracellular pathogen)
> **S** - **Spread** via **Actin** rockets
> **T** - **Transplacental** transmission (causes neonatal sepsis/abscesses)
> **E** - **Exudative inflammation** with neutrophils
> **R** - **Rash** (papular red rash in infected neonates)
> **I** - **Immunocompromised** and infants at high risk
> **A** - **Act A** protein (facilitates actin polymerization)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
