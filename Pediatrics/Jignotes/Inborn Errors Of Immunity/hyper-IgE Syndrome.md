---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 482
---

# hyper-IgE Syndrome

### **Hyper-IgE Syndrome (Job's Syndrome)**

Hyper-IgE syndrome (HIES), historically known as Job's syndrome, is a rare primary immunodeficiency disorder categorized under combined immunodeficiencies associated with syndromic features. It is characterized by the classic triad of recurrent staphylococcal skin abscesses, severe eczema, and markedly elevated levels of serum IgE. 

#### **Etiology and Genetics**
The condition exhibits genetic heterogeneity with both autosomal dominant and autosomal recessive forms, each presenting with a distinct clinical phenotype.

| Inheritance Pattern | Mutated Gene/Defect | Key Distinguishing Features |
| :--- | :--- | :--- |
| **Autosomal Dominant** | STAT3 gene (Signal Transducer and Activator of Transcription 3) | Skeletal defects, coarse facial features, persistent primary dentition, staphylococcal pneumonias, and pneumatoceles. |
| **Autosomal Recessive** | DOCK8 (Dedicator of cytokinesis 8), PGM3, or IL6ST | Recurrent severe viral skin infections, severe food allergies, asthma; lacks the skeletal and dental anomalies seen in the dominant form. |

> [!warning] Diagram Alert
> Flowchart illustrating the genetic classification of Hyper-IgE Syndromes separating STAT3 mutations and DOCK8 mutations with their distinct downstream clinical phenotypic features

#### **Clinical Manifestations**

**1. STAT3 Hyper-IgE Syndrome (Autosomal Dominant)**
This is the classic form of HIES. The clinical findings span immunological and non-immunological (syndromic) features:
*   **Immunological Features:**
    *   **Skin Infections:** Recurrent, severe [[staphylococcal infections]]. These frequently present as **cold abscesses**—they lack the classic signs of inflammation such as warmth, marked erythema, and severe pain due to a blunted localized inflammatory response.
    *   **Pulmonary Infections:** Recurrent [[pneumonia]], most commonly caused by *[[Staphylococcus aureus]]*. A hallmark complication is the formation of pneumatoceles (air-filled cysts within the lung parenchyma) following pulmonary infections.
    *   **Fungal Infections:** Chronic or recurrent [[mucocutaneous candidiasis]], frequently involving the oral mucosa (thrush) and the fingernails.
    *   **Dermatological:** Severe [[Acute Eczematous Dermatitis|eczema]] or atypical dermatitis that typically begins in early infancy. It differs slightly in distribution and characteristics from classic [[atopic dermatitis]].
*   **Syndromic / Non-Immunological Features:**
    *   **Craniofacial:** Coarse facial features (prominent forehead, deep-set eyes, broad nasal bridge, thick lower lip).
    *   **Dental:** Persistent primary dentition (failure of the baby teeth to shed normally, resulting in two rows of teeth as permanent teeth erupt).
    *   **Skeletal:** Joint hyperextensibility, scoliosis, and a high risk of bone fractures following minimal trauma.

**2. DOCK8 Deficiency (Autosomal Recessive HIES)**
This variant presents with elevated IgE and eczema but diverges significantly in its infectious and allergic profile:
*   **Viral Infections:** Highly susceptible to recurrent, severe, and recalcitrant cutaneous viral infections, including [[herpes simplex virus]], [[molluscum contagiosum]], and [[Human Papilloma Virus|human papillomavirus]] (severe warts).
*   **Allergic Disease:** High incidence of severe food allergies, environmental allergies, and asthma. 
*   **Absence of Syndromic Features:** Does *not* typically present with the skeletal defects, retained primary teeth, or pneumatoceles seen in STAT3 mutations.

#### **Laboratory Findings**
*   **Immunoglobulins:** Markedly elevated serum IgE levels, often exceeding 2,000 IU/mL and frequently reaching into the tens of thousands. 
*   **Blood Counts:** Peripheral [[Pulmonary Eosinophilia|eosinophilia]] is a nearly universal finding.
*   **Specialized Immune Assays:** In STAT3 mutations, flow cytometry may reveal a profound reduction in Th17 cells (which normally produce IL-17 and recruit neutrophils to sites of infection).

#### **Diagnosis**
*   **Clinical Suspicion:** Based on the triad of extreme IgE elevation, recurrent skin/lung infections, and severe eczema, supported by syndromic features in STAT3 disease.
*   **Confirmatory Testing:** Definitive diagnosis requires molecular genetic sequencing (e.g., targeted gene panels or whole exome sequencing) to identify mutations in *STAT3*, *DOCK8*, or other implicated genes.

#### **Management and Treatment**
Currently, there is no curative therapy for STAT3-HIES, and management is primarily supportive and prophylactic:
*   **Antimicrobial Prophylaxis:** Lifelong prophylactic anti-staphylococcal antibiotics (e.g., trimethoprim-sulfamethoxazole or appropriate alternatives) to prevent recurrent cold abscesses and pneumonias.
*   **Skin Care:** Aggressive management of eczema through hydration, emollients, and topical corticosteroids to maintain the skin barrier and prevent superinfection.
*   **Infection Control:** Prompt and aggressive treatment of any suspected bacterial or fungal infection. Antifungal therapy (e.g., fluconazole) may be required for recurrent candidiasis.
*   **Dental and Orthopedic Care:** Surgical extraction of primary teeth may be required to allow the proper eruption of permanent teeth. Regular monitoring for scoliosis and fractures.
*   **Curative Options:** For specific recessive variants like DOCK8 deficiency, hematopoietic stem cell transplantation (HSCT) has been successfully utilized and can be curative for the immune defect. 

***

### **Mnemonic for STAT3 Hyper-IgE Syndrome**
Remember the word **FATED** to recall the classic features of STAT3 (Job's) Syndrome:
*   **F** - **F**acies (coarse facial features)
*   **A** - **A**bscesses (recurrent "cold" staphylococcal skin abscesses)
*   **T** - **T**eeth (retained primary teeth)
*   **E** - **E**levated IgE / **E**osinophilia
*   **D** - **D**ermatologic issues (severe eczema)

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
