---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 939
---

# Phenoxymethyl Penicillin

### **Phenoxymethyl Penicillin (Penicillin V)**

Phenoxymethyl penicillin, commonly known as **Penicillin V**, is a natural, narrow-spectrum, acid-resistant beta-lactam antibiotic. It is the orally active counterpart to intravenous [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] (benzylpenicillin) and is primarily utilized for the treatment of mild to moderate bacterial infections.

#### **Mechanism of Action**
*   **Target:** Binds to specific penicillin-binding proteins (PBPs) located inside the bacterial cell wall.
*   **Action:** Inhibits the final transpeptidation step of peptidoglycan synthesis, preventing cell wall cross-linking. 
*   **Effect:** Leads to the activation of autolysins and causes bacterial cell lysis. It is fundamentally **bactericidal**.

> [!warning] Diagram Alert
> flowchart showing the mechanism of beta-lactam antibiotics binding to penicillin-binding proteins and inhibiting peptidoglycan cross-linking leading to bacterial cell lysis

#### **Pharmacokinetics (ADME)**
*   **Absorption:** The major virtue of Penicillin V over Penicillin G is that it is much more stable in an acidic medium. It is well absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], yielding plasma concentrations two to five times higher than those provided by oral Penicillin G. 
*   **Peak Levels:** Absorption is rapid, with maximal concentrations in the blood attained within 30 to 60 minutes. 
*   **Food Interactions:** The ingestion of food can interfere with the enteric absorption of all penicillins. Therefore, oral penicillins like Penicillin V should be administered on an empty stomachâ€”at least 30 minutes before a meal or 2 hours after.
*   **Distribution:** Distributed widely in body tissues but has poor penetration across the Blood-Brain Barrier.
*   **Excretion:** Rapidly eliminated primarily via the kidneys. 

#### **Spectrum of Activity and Clinical Uses**
Penicillin V has a narrow [[Halogens as disinfectant#Antimicrobial Spectrum|antimicrobial spectrum]], acting predominantly against Gram-positive bacteria and some Gram-negative bacteria. Because it attains relatively low plasma concentrations compared to parenteral penicillins, its use is restricted to specific, mild infections.

**Key Clinical Indications:**
1.  **Mild [[Streptococcal infections]] & [[Pneumococcal infections]]:** Used for mild respiratory tract infections, pharyngitis, and skin infections caused by susceptible strains.
2.  **Trench mouth:** Also known as acute necrotizing ulcerative gingivitis (ANUG). In this mixed infection (caused by spirochetes and fusobacteria), oral Penicillin V is generally combined with [[metronidazole]] to achieve clinical resolution.

#### **Resistance**
Like natural Penicillin G, Penicillin V is highly susceptible to destruction by bacterial beta-lactamase enzymes (specifically penicillinase). Strains of [[Staphylococcus aureus]] and other bacteria that produce these enzymes are inherently resistant to this drug. 

#### **Adverse Effects**
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** The most significant risk, ranging from mild maculopapular rash and [[urticaria]] to life-threatening [[anaphylaxis]].
*   **Gastrointestinal disturbances:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] can occur, as is common with many oral antibiotics. 

#### **Comparison: Penicillin V vs. Penicillin G**

| Feature | Penicillin V (Phenoxymethyl Penicillin) | Penicillin G (Benzylpenicillin) |
| :--- | :--- | :--- |
| **Acid Stability** | Highly stable in gastric acid | Acid-labile (destroyed by gastric acid) |
| **Preferred Route** | Oral | Intravenous / Intramuscular |
| **Plasma Concentrations** | Lower (suitable for mild infections) | High (suitable for severe/systemic infections) |
| **Susceptibility to Penicillinase** | Yes | Yes |

**Mnemonic to Remember Penicillin V:**
> **"V stands for Via the mouth (Oral)"**
> *Penicillin **V** is the acid-stable, **V**ery oral form used for mild infections, whereas Penicillin **G** is destroyed by **G**astric acid and is given via **G**luteal (IM) or IV routes.*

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
