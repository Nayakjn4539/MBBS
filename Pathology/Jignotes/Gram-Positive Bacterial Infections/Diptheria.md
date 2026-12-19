---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 276
---

# Diptheria

### **Etiology and Transmission**
*   **Causative Organism:** [[Corynebacterium diphtheriae]], which is a slender, aerobic Gram-positive rod with characteristically clubbed ends.
*   **Mode of Transmission:** The infection spreads from person to person via respiratory droplets or through direct contact with a skin exudate.
*   **Incubation Period:** Typically ranges from 3 to 4 days.

### **Clinical Types**
Depending on the site of involvement, diphtheria is broadly classified into two forms:
1.  **Respiratory Diphtheria:** The most common form, primarily causing infection of the pharynx, but it can also involve the nasal cavity, larynx, or trachea.
2.  **Cutaneous Diphtheria:** This form causes chronic skin ulcers covered with a dirty gray membrane, but it typically lacks the severe systemic toxin-mediated damage seen in the respiratory form.

### **Pathogenesis and Toxin Mechanism**
The virulence of *C. diphtheriae* is heavily dependent on its ability to produce a potent exotoxin.
*   **Toxin Production:** The organism elaborates a highly potent, phage-encoded A-B exotoxin.
*   **Mechanism of Action:** 
    *   The A-B toxin binds to receptors on the host cell surface and is internalized.
    *   The active 'A' fragment of the toxin halts host cell protein synthesis.
    *   It achieves this by catalyzing the covalent transfer of adenosine diphosphate (ADP)-ribose to elongation factor-2 (EF-2), thereby inactivating it. 
    *   A single toxin molecule can ADP-ribosylate and inactivate over a million EF-2 molecules, leading to rapid cell death.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of diphtheria A-B exotoxin entering the host cell, causing ADP-ribosylation of EF-2, and leading to the cessation of protein synthesis and cell death

### **Morphological Features**
*   **Site of Lesion:** The inhaled bacilli proliferate at the site of attachment on the mucosa of the [[nasopharynx]], [[oropharynx]], tonsils, larynx, or trachea.
*   **Pseudomembrane Formation:**
    *   The release of the exotoxin causes intense epithelial necrosis, accompanied by an outpouring of a dense fibrinosuppurative exudate (rich in neutrophils and fibrin).
    *   Coagulation of this exudate on the ulcerated necrotic surface forms a characteristic tough, dirty, gray to black superficial membrane known as a pseudomembrane.
    *   It is termed a "pseudomembrane" because it is composed of necrotic debris, fibrin, and inflammatory cells rather than viable host tissue.
    *   **Clinical Hallmark:** The pseudomembrane is tightly adherent to the underlying inflamed and highly vascularized tissue bed. Attempts to scrape or slough it off result in profound bleeding.
*   **Microscopy:** The tissue underlying the membrane shows an intense neutrophilic infiltrate, marked vascular congestion, interstitial [[edema]], and fibrin exudation.

### **Clinical Features and Complications**
*   **Local Respiratory Effects:**
    *   Patients typically present with fever, chills, malaise, and a severe sore throat.
    *   Accompanying cervical lymphadenitis can be severe, causing a characteristic massive swelling of the neck clinically referred to as bull neck diphtheria.
    *   Sloughing or dislodgement of the thick pseudomembrane can completely obstruct the airways, leading to fatal asphyxiation.
*   **Systemic Effects (Due to Toxin Absorption):**
    *   **Heart:** The toxin can cause profound myocardial necrosis, which may present as [[Heart failure|congestive heart failure]] or lethal cardiac arrhythmias.
    *   **Nervous System:** Toxicity to nerves causes polyneuritis resulting in the loss of motor function (e.g., inability to swallow).
    *   **Other Organs:** Distant injurious effects can also lead to parenchymal necrosis in the liver, kidneys, and [[Adrenal Glands - Anatomy and Physiology|adrenal glands]].

> **Mnemonic for Diphtheria Complications: MANA**
> **M**yocarditis (Myocardial necrosis)
> **A**irway obstruction (Asphyxiation via pseudomembrane)
> **N**europathy (Polyneuritis / motor loss)
> **A**drenal & renal parenchymal necrosis

### **Diagnosis and Prevention**
*   **Diagnosis:** Primarily a clinical diagnosis based on the presence of the pseudomembrane, supported by microbiological culture. It must be carefully distinguished from the exudative membrane formed in severe streptococcal infection.
*   **Prevention:** Highly effective immunization is achieved using the diphtheria toxoid (a formalin-fixed toxin), which stimulates the host's production of toxin-neutralizing antibodies and prevents the lethal effects of the disease.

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
