---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1087
---

# Valacyclovir

### Overview of Valacyclovir

Valacyclovir is an orally administered antiviral agent and the L-valyl ester prodrug of [[acyclovir]]. It was specifically developed to overcome the poor oral bioavailability of acyclovir and has become a cornerstone in the management of infections caused by the herpesvirus family.

> [!warning] Diagram Alert
> Flowchart demonstrating the oral absorption of Valacyclovir, its first-pass hepatic conversion to Acyclovir, and the subsequent intracellular phosphorylation steps by viral thymidine kinase

### Mechanism of Action

Because it is a prodrug, valacyclovir has no intrinsic antiviral activity until it is metabolically converted in the body.
1. **Conversion:** Upon oral ingestion, valacyclovir undergoes rapid and extensive first-pass metabolism by intestinal and hepatic enzymes (esterases) to yield active acyclovir and the amino acid L-valine. 
2. **Phosphorylation:** The liberated acyclovir requires three phosphorylation steps for activation. The crucial first step is catalyzed almost exclusively by viral thymidine kinase, ensuring the drug is activated primarily within virus-infected cells. 
3. **Chain Termination:** Cellular kinases complete the phosphorylation to acyclovir triphosphate, which competitively inhibits viral DNA polymerase and gets incorporated into the growing viral DNA chain, causing premature chain termination.

### Spectrum of Activity

The clinical efficacy of valacyclovir corresponds to the target spectrum of acyclovir. It is effective against the following viruses in descending order of susceptibility:
*   Herpes simplex virus type 1 (HSV-1) 
*   Herpes simplex virus type 2 (HSV-2)
*   [[Varicella-zoster virus]] ([[HSV Infection|VZV]])
*   [[Epstein-Barr virus]] (EBV)
*   [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (Cytomegalovirus) = Human herpesvirus 6 (HHV-6)

### Pharmacokinetics (ADME)

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Rapidly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Bioavailability** | Greatly improved compared to acyclovir. The absolute oral bioavailability of acyclovir derived from valacyclovir is approximately **54% to 70%** (compared to only ~20% for oral acyclovir). |
| **Distribution** | Distributes widely. It is known to concentrate in [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]]. |
| **Metabolism** | Rapidly hydrolyzed during intestinal absorption and hepatic first-pass to acyclovir. |
| **Excretion** | Clearance is primarily via [[Excretion of Drugs#Renal Excretion\|renal excretion]] (glomerular filtration and tubular secretion) of acyclovir. The elimination half-life is approximately 2.5 to 3.3 hours but is significantly prolonged in patients with renal impairment. |

*Clinical Note:* Because of its high bioavailability, oral valacyclovir achieves serum levels of acyclovir that are comparable to those achieved following intravenous administration of acyclovir. 

### Clinical Indications & Uses

*   **[[Genital Herpes]] & Orolabial Herpes:** Used for both initial episodes (where clinical benefits are most pronounced) and recurrent infections. 
*   **Herpes Zoster (Shingles):** Effective in accelerating the healing of lesions and reducing acute viral shedding. 
*   **Long-term Suppression:** Continuous oral suppression (e.g., for 6 months) reduces the risk of VZV infection and is used in immunocompromised patients or those with frequent recurrences of genital herpes.
*   **CMV Disease:** Occasionally utilized in the prophylaxis and management of CMV in susceptible populations.

### Dosage and Administration

*   **Standard Adult Dose:** Usually 0.5 to 1 g taken twice daily (BD) or 0.5 to 2 g/day divided every 12 hours, generally for 3 to 10 days depending on the indication (initial vs. recurrent episodes). 
*   *Dose Adjustment:* Since elimination depends heavily on kidney function, dosages must be carefully reduced in patients with [[Acute renal failure|renal failure]] to prevent toxicity. 

### Adverse Effects & Toxicity

Valacyclovir is generally well tolerated, sharing the safe toxicity profile of acyclovir, but high doses or accumulation can lead to distinct adverse reactions:
*   **Gastrointestinal:** Nausea, vomiting, and abdominal pain.
*   **Neurological Toxicity:** High doses (particularly in patients with [[AIDS]] or renal impairment) can cause prominent CNS disturbances including confusion, hallucinations, and [[seizures]]. 
*   **Renal Toxicity:** Can precipitate in the renal tubules (crystalluria) if the patient is dehydrated, leading to acute renal failure. Adequate hydration is imperative.

### Mnemonic for Valacyclovir

To remember the key features of Valacyclovir, think of the acronym **"VAL"**:
*   **V** - **V**iral DNA polymerase inhibitor (via conversion to acyclovir)
*   **A** - **A**bsorption is awesome! (~70% bioavailability vs 20% for oral acyclovir)
*   **L** - **L**-valyl ester (the specific chemical modification that makes it a prodrug)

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
