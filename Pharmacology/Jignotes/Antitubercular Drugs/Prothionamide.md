---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1028
---
# Prothionamide

### **Classification and Overview**
Prothionamide (and its closely related ethyl analogue, [[Ethionamide]]) is a synthetic **second-line antitubercular drug** belonging to the class of thioamides. 
* It is primarily utilized as a **Group C drug** in the treatment of multidrug-resistant tuberculosis (MDR-TB) and extensively drug-resistant tuberculosis (XDR-TB).
* Prothionamide and Ethionamide share an identical mechanism of action, efficacy, and toxicity profile, and exhibit **complete cross-resistance** with each other.

---

### **Mechanism of Action**
Prothionamide is a **prodrug** that requires enzymatic activation within the mycobacterial cell.

1. **Entry and Activation:** The drug passively diffuses into the mycobacterial cell. It is activated by the mycobacterial enzyme **EthA** (an NADPH-specific, FAD-containing monooxygenase) into an active sulfoxide intermediate.
2. **Target Inhibition:** The active intermediate covalently binds to NAD+ and competitively inhibits the **inhA gene product** (enoyl-acyl carrier protein reductase of fatty acid synthase II).
3. **Bactericidal Effect:** This inhibition blocks the synthesis of mycolic acid, a crucial structural component of the mycobacterial cell wall, ultimately leading to cell death and impaired cell wall synthesis.

*Note:* Although [[Isoniazid]] (INH) also targets the same inhA enzyme, it is activated by a different enzyme (KatG). Therefore, cross-resistance between Prothionamide and Isoniazid only occurs if the genetic mutation lies within the inhA gene or its promoter, but not if the mutation is in the activation enzymes.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular entry of Prothionamide, its activation by the EthA monooxygenase enzyme, and the subsequent downstream inhibition of InhA resulting in impaired mycolic acid synthesis

---

### **Antimicrobial Spectrum and Resistance**
* **Spectrum:** Broad activity against both **intracellular and extracellular** populations of *[[Mycobacterium tuberculosis]]*. Also demonstrates activity against several atypical mycobacteria, including *Mycobacterium avium complex* (MAC) and *Mycobacterium kansasii*.
* **Bacteriostatic vs. Bactericidal:** It is primarily bacteriostatic but can be bactericidal at higher concentrations.
* **Mechanisms of Resistance:**
  * **ethA gene mutation:** Alters the EthA activation enzyme (most common mechanism; confers resistance to Prothionamide/Ethionamide but not INH).
  * **inhA gene mutation:** Alters the target enzyme or causes overexpression via promoter mutations (confers cross-resistance to both Prothionamide and Isoniazid).
  * **etaR gene mutation:** Modifies the transcriptional repressor regulating EthA expression.

---

### **Pharmacokinetics (ADME)**

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Rapid and nearly 100% oral bioavailability. |
| **Distribution** | Widely distributed throughout the body. Excellent penetration into the [[cerebrospinal fluid]] (CSF) and brain, making it useful for [[tuberculous meningitis]]. |
| **Metabolism** | Undergoes extensive hepatic metabolism into inactive metabolites. It has a short biological half-life (t1/2) of approximately 2-3 hours. |
| **Excretion** | Excreted primarily via the kidneys (urine) as inactive metabolites; less than 1% is excreted unchanged. |

---

### **Adverse Effects**
Prothionamide and Ethionamide are notoriously poorly tolerated drugs. Adverse effects are frequently dose-limiting. 

**Mnemonic to remember adverse effects: PHONED**
* **P** - **[[Postural hypotension]]** (severe)
* **H** - **Hepatotoxicity** (hepatitis occurs in ~5% of cases; regular [[liver function tests]] are mandatory)
* **O** - **Olfactory disturbances** and [[optic neuritis]] (blurred vision, diplopia)
* **N** - **Neurotoxicity** (both central and peripheral: depression, restlessness, tremors, hallucinations, and [[Inherited Peripheral Neuropathy|peripheral neuropathy]])
* **E** - **Endocrine disturbances** ([[gynecomastia]], alopecia, impotence, menorrhagia)
* **D** - **Dyspepsia / Gastrointestinal toxicity** (most common side effect; up to 50% of patients experience severe anorexia, nausea, vomiting, and a metallic taste)

*Clinical Pearl:* The co-administration of **[[Vitamin B6|Pyridoxine]] (Vitamin B6)** is highly recommended to prevent or alleviate the neurological side effects.

---

### **Clinical Uses & Administration**
1. **Drug-Resistant Tuberculosis:** Used strictly as a second-line, reserve combination agent for MDR-TB and XDR-TB when first-line therapies ([[Rifampin]], Isoniazid, [[Pyrazinamide]], [[Ethambutol]]) have failed or cannot be used due to resistance/toxicity.
2. **[[Leprosy]]:** Occasionally utilized in alternative multi-drug regimens for Hansen's disease when standard components are contraindicated.
3. **Administration Guidelines:** 
   * Best administered orally with meals or in divided doses to minimize severe gastric irritation.
   * Typical adult dose: 250 mg twice daily, slowly increased by 125 mg/day to a maximum of 15-20 mg/kg/day (not exceeding 1 gram daily).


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
