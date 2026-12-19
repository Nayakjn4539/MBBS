---
status: pending
tags: []
subject: Pediatrics
topic: Otorhinolaryngology
up: 311
---

# Macroglossia

### **Definition**
Macroglossia refers to a disproportionately large [[tongue]] compared to the other structures of the [[oral cavity]]. It can lead to significant functional limitations, including respiratory distress and feeding problems, making early identification and management critical.

---

### **Etiology**
The causes of macroglossia can be broadly classified into congenital/syndromic, metabolic, and acquired categories. 

#### **1. Congenital and Genetic Syndromes**
*   **[[Down syndrome]] (Trisomy 21):** Commonly presents with a protruding tongue accompanied by general [[Lower Motor Neurons|hypotonia]] and characteristic facial features.
*   **Beckwith-Wiedemann syndrome:** A classical overgrowth syndrome presenting with macroglossia, macrosomia, neonatal [[Hypoglycemia in neonate|hypoglycemia]], and abdominal wall defects (e.g., exomphalos). The large, asymmetrical tongue may require surgical reduction and close monitoring for abdominal tumors like [[hepatoblastoma]].
*   **[[Neurofibromatosis]]:** Can be associated with a disproportionately large tongue.

#### **2. Endocrine and Metabolic Disorders**
*   **[[Congenital hypothyroidism]] (Cretinism):** Manifests with a large, myxoedematous tongue that protrudes from the mouth, potentially interfering with feeding and breathing.
*   **[[Pompe disease]] (Glycogen storage disease type II):** Features severe macroglossia due to the accumulation of glycogen in muscle tissues, often simulating cretinism, accompanied by generalized hypotonia and hypertrophic cardiomyopathy. 
*   **[[Mucopolysaccharidoses]] (e.g., [[Lysosomal storage disorders|Hurler syndrome]]):** Accumulation of mucopolysaccharides leads to an enlarged tongue, coarse facial features, and corneal clouding.

#### **3. Acquired Causes**
*   **Infections:** Deep tissue infections of the head and neck can lead to acute tongue swelling.
*   **Trauma:** Post-traumatic edema or hematoma formation.
*   **Tumors and Vascular malformations:** Benign or malignant neoplastic growths, [[Vascular Anomalies|hemangiomas]], or lymphangiomas infiltrating the tongue tissue.

| **Category** | **Specific Conditions / Pathologies** |
| :--- | :--- |
| **Congenital/Syndromic** | Down syndrome, Beckwith-Wiedemann syndrome, Neurofibromatosis |
| **Metabolic/Endocrine** | Congenital hypothyroidism, Pompe disease, Mucopolysaccharidoses |
| **Acquired** | Infections, Trauma, Tumors, Vascular malformations |

---

### **Clinical Manifestations and Complications**
A significantly enlarged tongue can disrupt the normal anatomy and physiology of the upper aerodigestive tract. The primary clinical features include:
*   **Airway obstruction:** The tongue may prolapse posteriorly, causing stridor, [[Cyanosis in newborn|cyanosis]], or obstructive sleep apnea.
*   **Feeding difficulty (Dysphagia):** Incoordination of the swallowing reflex leads to poor weight gain and choking.
*   **Speech impairment:** Articulation is impaired, leading to delayed or altered speech and language development.
*   **Drooling (Sialorrhea):** Due to the inability to maintain oral competence and swallow normal salivary flow.
*   **Orodental abnormalities:** The chronic outward and lateral pressure exerted by the large tongue leads to abnormal growth of the alveolus and dentition (e.g., malocclusion, anterior open bite).

---

### **Management**
The management of macroglossia requires a multidisciplinary approach involving pediatricians, otorhinolaryngologists, speech therapists, and orthodontists.

#### **1. Medical Management**
*   **Treat the underlying cause:** E.g., [[thyroxine]] supplementation for congenital hypothyroidism or enzyme replacement therapy (recombinant human alpha-glucosidase) for Pompe disease. 
*   **Airway Support:** In severe cases with airway obstruction, nursing in a prone position, using an oropharyngeal airway, or occasionally establishing a [[tracheostomy]] might be required until definitive treatment is performed.

#### **2. Rehabilitation and Supportive Care**
*   **Speech rehabilitation:** Early intervention by a speech and language therapist is crucial for optimizing communication skills.
*   **Oromotor training:** Helps in managing drooling and improving swallowing coordination.
*   **Orthodontic support:** Corrective dental procedures are often necessary to realign the dentition and correct jaw deformities.

#### **3. Surgical Intervention**
*   **Surgical reduction (Glossectomy):** Indicated when the tongue size causes severe airway obstruction, insurmountable feeding problems, or uncorrectable speech and orthodontic deformities. Surgical wedges are removed to reduce the tongue's volume while preserving its neurovascular supply and mobility.

> [!warning] Diagram Alert
> flowchart showing the diagnostic approach and management of macroglossia

---

### **Mnemonic for Causes of Macroglossia**

**BIG TONGUE**
*   **B**eckwith-Wiedemann syndrome
*   **I**nfections / Idiopathic
*   **G**enetic (Down syndrome)
*   **T**umors / Trauma
*   **O**bstructive issues (major complication)
*   **N**eurofibromatosis
*   **G**lycogen storage diseases (Pompe disease)
*   **U**nderactive thyroid (Congenital hypothyroidism)
*   **E**nlarged structures (Mucopolysaccharidoses)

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
