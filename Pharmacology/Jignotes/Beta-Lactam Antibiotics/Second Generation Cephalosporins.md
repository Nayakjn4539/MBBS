---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 959
---

# Second Generation Cephalosporins

Second generation cephalosporins are a class of Beta-Lactam Antibiotics that exhibit an extended gram-negative spectrum of activity compared to the first generation, while maintaining adequate efficacy against gram-positive bacteria. Certain agents within this class also possess significant activity against anaerobic bacteria.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of bacterial cell wall synthesis by cephalosporins binding to Penicillin-Binding Proteins (PBPs) and disrupting peptidoglycan cross-linking

#### Classification and Routes of Administration
The drugs in this class are divided based on their primary routes of administration:

| Route of Administration | Drug Name | Notes |
| :--- | :--- | :--- |
| **Oral** | Cefaclor | High incidence of serum sickness-like reactions in children |
| | Cefuroxime axetil | Good oral bioavailability; used widely for respiratory tract infections |
| | Cefprozil | Longer half-life allowing twice-daily dosing |
| **Parenteral (IV/IM)** | Cefuroxime | Can cross the [[Blood-Brain Barrier\|blood-brain barrier]] |
| | Cefoxitin | Belongs to the cephamycin subclass; excellent anaerobic coverage |
| | Cefotetan | Belongs to the cephamycin subclass; features a unique side chain |

> **Mnemonic for Second Generation Cephalosporins:**
> **"Two FURious FOXes are PROud of their FACts and TEa"**
> 2nd Gen: ce**FUR**oxime, ce**FOX**itin, cef**PRO**zil, ce**FAC**lor, cefo**TE**tan

#### Antimicrobial Spectrum
The spectrum of activity is broader than first-generation agents, primarily due to increased resistance to bacterial beta-lactamases.

*   **Gram-Positive Organisms:** Active against methicillin-susceptible Staphylococcus aureus (MSSA) and Streptococcus pneumoniae.
*   **Gram-Negative Organisms:** 
    > **Mnemonic for Gram-Negative Coverage: HEN PEcK**
    > *   **H** - [[Haemophilus influenzae]]
    > *   **E** - Enterobacter aerogenes
    > *   **N** - Neisseria spp.
    > *   **P** - Proteus mirabilis
    > *   **E** - [[Escherichia coli]]
    > *   **c** - **K** - Klebsiella pneumoniae
*   **Anaerobes:** Cefoxitin and Cefotetan are uniquely active against Bacteroides fragilis and other anaerobes.

#### Mechanism of Action
1.  Bind to specific Penicillin-Binding Proteins (PBPs) located inside the bacterial cell wall.
2.  Inhibit the **transpeptidation** step of peptidoglycan synthesis, which halts cell wall assembly.
3.  Activate bacterial autolysins, resulting in bacterial cell lysis and death (**bactericidal** effect).

#### Pharmacokinetics (ADME)
*   **Absorption:** Oral agents (like cefuroxime axetil) are well absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Distribution:** Most second-generation agents have poor penetration into the [[cerebrospinal fluid]] (CSF). The major exception is Cefuroxime, which achieves therapeutic levels in the CSF and can be used for bacterial meningitis (though third-generation agents are generally preferred).
*   **Excretion:** Eliminated primarily unchanged via the kidneys via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular secretion]]. Dosage must be adjusted in patients with renal impairment or [[chronic kidney disease]].

#### Clinical Indications
*   **Upper Respiratory Tract Infections and Lower Respiratory Tract Infections:** Effective for [[otitis media]], acute bacterial sinusitis, and community-acquired pneumonia (especially those caused by *H. influenzae* or *M. catarrhalis*).
*   **Surgical Prophylaxis:** Cefoxitin and Cefotetan are the drugs of choice for prophylaxis in colorectal surgery and appendectomy due to their excellent coverage against enteric anaerobes and gram-negative bacilli.
*   **[[Pelvic Inflammatory Disease]] (PID):** Cefoxitin (often combined with [[doxycycline]]) is a standard regimen.
*   **Skin and Soft Tissue Infections:** Useful for mild-to-moderate infections caused by susceptible staphylococci and streptococci.

#### Adverse Effects
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Ranges from mild maculopapular rash to life-threatening [[anaphylaxis]]. There is a small cross-reactivity risk (1-2%) in patients with a confirmed penicillin allergy.
*   **Gastrointestinal distress:** Nausea, vomiting, and diarrhea. Risk of [[pseudomembranous colitis]] caused by [[Clostridium difficile]] overgrowth.
*   **Unique Toxicity of Cefotetan:** This drug possesses a **methylthiotetrazole side chain (MTT side chain)**, which leads to two specific, high-yield adverse effects:
    1.  **Disulfiram-like reaction:** Inhibits aldehyde dehydrogenase, causing flushing, tachycardia, and nausea if consumed with alcohol.
    2.  **Hypoprothrombinemia:** Inhibits Vitamin K epoxide reductase, leading to a bleeding diathesis. This can be prevented or treated by administering [[Vitamin K]].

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
