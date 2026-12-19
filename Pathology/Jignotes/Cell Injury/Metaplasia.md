---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 27
---

# Metaplasia

### Metaplasia: An Overview

**Definition** 
Metaplasia is a reversible adaptive change in which one fully differentiated (adult) cell type—either epithelial or mesenchymal—is replaced by another fully differentiated cell type. It represents a cellular adaptation to persistent, sublethal stress, replacing cells that are sensitive to the stress with cell types better suited to withstand the adverse environment.

**Key Characteristics**
*   *Reversibility:* The process is fully reversible if the inciting noxious stimulus is removed.
*   *Cellular Trade-off:* While the new cell type provides a survival advantage against the stressor, it usually comes at the cost of losing important protective mechanisms or specialized functions.
*   *Progression Risk:* Persistent stimuli driving metaplasia may eventually predispose the tissue to dysplasia and malignant transformation ([[Clinical Aspects of Neoplasia|neoplasia]]).

> [!warning] Diagram Alert
> flowchart showing normal epithelium transforming into metaplastic epithelium under stress, and reverting upon stress removal, but progressing to dysplasia if stress persists

### Pathogenesis and Mechanism

Metaplasia does *not* result from a change in the phenotype of an already differentiated cell. Instead, it is the result of the **reprogramming of [[Haematopoetic Stem cell transplantation|stem cells]]** that exist in normal tissues or of undifferentiated mesenchymal cells present in connective tissue. 

1.  **Stimulus Recognition:** External stressors (e.g., toxins, altered pH, chronic inflammation) alter the local microenvironment.
2.  **Signal Transduction:** [[Cytokines]], growth factors, and extracellular matrix components send signals to tissue-resident stem cells.
3.  **Genetic Reprogramming:** These signals promote the expression of specific [[Cellular Activation#Transcription Factors|transcription factors]] that drive the precursor cells to differentiate along a new pathway.

### Classification and Types of Metaplasia

Metaplasia is broadly classified based on the tissue of origin into **Epithelial Metaplasia** and **Mesenchymal (Connective Tissue) Metaplasia**.

#### 1. Epithelial Metaplasia
This is the most common form of metaplasia. It generally involves the replacement of a fragile epithelial layer with a more robust one, or vice versa, depending on the environmental stress.

| Metaplasia Type | Original Tissue | Metaplastic Tissue | Trigger/Stress Factor | Clinical Example |
| :--- | :--- | :--- | :--- | :--- |
| **Squamous Metaplasia** | Pseudostratified ciliated columnar epithelium | Stratified squamous epithelium | Cigarette smoke, chronic irritation | Respiratory tract in chronic smokers |
| **Squamous Metaplasia** | Transitional epithelium | Stratified squamous epithelium | Bladder calculus (stones), Schistosoma infection | Urinary bladder |
| **Squamous Metaplasia** | Columnar epithelium | Stratified squamous epithelium | [[Vitamin A#Vitamin A Deficiency\|Vitamin A deficiency]] | Cornea, respiratory tract |
| **Columnar (Intestinal) Metaplasia** | Stratified squamous epithelium | Columnar epithelium with goblet cells | Chronic gastric acid reflux | Barrett esophagus |

> [!warning] Diagram Alert
> microscopic comparison of normal pseudostratified ciliated columnar epithelium transitioning abruptly into stratified squamous epithelium

#### 2. Mesenchymal (Connective Tissue) Metaplasia
This type involves the formation of mesenchymal tissues (like cartilage, bone, or adipose tissue) in sites where they are not normally found. It is usually a response to tissue damage or injury rather than a strict adaptive response.

| Metaplasia Type | Original Tissue | Metaplastic Tissue | Trigger/Stress Factor | Clinical Example |
| :--- | :--- | :--- | :--- | :--- |
| **Osseous Metaplasia** | Intramuscular connective tissue | Woven bone / Lamellar bone | Trauma / Intramuscular hemorrhage | [[Myositis ossificans]] |

### Clinical Examples and Significance

#### A. Squamous Metaplasia of the Respiratory Tract
*   **Mechanism:** The normal pseudostratified ciliated columnar epithelium of the trachea and bronchi is replaced by rugged stratified squamous epithelium in response to chronic irritation from cigarette smoke.
*   **Consequences:** The rugged squamous cells can survive the noxious chemicals in smoke. However, the respiratory tract loses important defense mechanisms, specifically mucus secretion and **ciliary clearance**.
*   **Complications:** Lack of ciliary action predisposes the patient to recurrent respiratory infections. If smoking continues, squamous metaplasia can progress to squamous dysplasia and eventually squamous cell carcinoma of the lung.

#### B. Barrett Esophagus (Intestinal Metaplasia)
*   **Mechanism:** Caused by chronic [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD). The highly acidic gastric contents reflux into the lower esophagus, damaging the normal stratified squamous epithelium. 
*   **Adaptation:** The squamous epithelium is replaced by columnar epithelium containing goblet cells (typical of the intestine), which are better equipped to handle the acidic environment by secreting protective mucin.
*   **Complications:** This specific change carries a significant risk of progressing to adenocarcinoma of the esophagus.

#### C. Vitamin A Deficiency
*   **Mechanism:** Retinoic acid (Vitamin A) is essential for the maintenance of specialized epithelia. Its deficiency induces squamous metaplasia in the respiratory lining, urinary tract, and the conjunctiva/cornea.
*   **Consequences:** In the eye, this leads to [[xerophthalmia]] (dry eyes) and eventually destruction of the cornea (keratomalacia).

#### D. Myositis Ossificans
*   **Mechanism:** A classic example of mesenchymal metaplasia. Following severe muscle trauma or bone fracture, muscle tissue undergoes osseous metaplasia, forming bone inside the muscle tissue.
*   **Clinical Note:** This is not a neoplastic process but a misdirected healing response.

### Mnemonic to Remember Common Metaplasias

Use the mnemonic **"CHANGE"** to recall the essential features and examples of metaplasia:
*   **C** - **C**ervix & **C**olumnar epithelium (both undergo squamous metaplasia under stress).
*   **H** - **H**abitat alteration (Metaplasia is driven by a change in the cellular environment/stress).
*   **A** - **A**irways (Squamous metaplasia in smokers).
*   **N** - **N**eoplasia risk (If the stressor persists, metaplasia $\rightarrow$ dysplasia $\rightarrow$ cancer).
*   **G** - **G**astric acid reflux (Causes Barrett esophagus / intestinal metaplasia).
*   **E** - **E**xtraskeletal bone formation (Myositis ossificans).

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
