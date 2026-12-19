---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 90
---
# Effect of delay in transport on various specimens

### Impact of Delayed Specimen Transport on Laboratory Diagnosis

Prompt transportation of clinical specimens is a critical step in the laboratory diagnosis of bacterial diseases. Any delay in transporting the specimen from the patient to the microbiology laboratory can significantly alter the quality of the sample and lead to false-negative or false-positive results. 

**General Consequences of Delayed Transport:**
*   **Death of Fastidious Organisms:** Delicate pathogens may quickly lose viability due to changes in temperature, pH, or drying out.
*   **Overgrowth of Commensals:** Normal flora or contaminating bacteria may rapidly multiply and outgrow the actual pathogen, masking its presence.
*   **Exposure to Oxygen:** Obligate anaerobes rapidly die upon exposure to atmospheric oxygen during prolonged transit.
*   **Lysis of Cells:** Delay can lead to the disintegration of [[Functions of Blood|leukocytes]] (pus cells) and other cellular elements essential for microscopic evaluation.

---

### Specimen-Specific Effects and Mitigation Strategies

#### 1. [[Cerebrospinal Fluid]] (CSF)
*   **Effect of Delay:** Highly fastidious agents of pyogenic meningitis, such as *[[Neisseria meningitidis]]*, *[[Haemophilus influenzae]]*, and *Streptococcus pneumoniae*, are extremely sensitive to environmental changes and low temperatures. 
*   **Mitigation:** CSF specimens must be processed immediately. **Never refrigerate CSF**, as these specific pathogens will die at cold temperatures. If a short delay is unavoidable, the specimen must be kept at 37°C or enriched in *Brain Heart Infusion broth* (BHI).

#### 2. Urine Specimens
*   **Effect of Delay:** Urine is an excellent culture medium. A delay at room temperature allows contaminating commensal flora (e.g., *[[Escherichia coli]]*, *[[Klebsiella]]*) to multiply rapidly, leading to falsely elevated colony counts that mimic a urinary tract infection (UTI).
*   **Mitigation:** If a delay in processing is expected, the urine sample must be refrigerated immediately at 4°C. Alternatively, chemical preservatives like *boric acid* can be added to maintain the bacterial count at its original level.

#### 3. Fecal Specimens (Stool)
*   **Effect of Delay:** A drop in pH due to the metabolism of normal gut flora can rapidly kill sensitive enteric pathogens. For instance, *[[Shigella]]* species are highly sensitive to acidic environments and delays in plating.
*   **Mitigation:** Specimens must be transported in appropriate transport media to maintain viability while preventing the overgrowth of commensals.
    *   For *[[Vibrio cholerae]]*: Use *Venkatraman-Ramakrishnan medium* (VR medium), *Alkaline peptone water*, or *Cary-Blair medium*. 
    *   For *Shigella*: Use *Sach's buffered glycerol saline*. Do not use the alkaline transport media meant for vibrios, as it is inhibitory to *Shigella*. 
    *   If transport media is unavailable, strips of blotting paper soaked in watery stool can be used for *Vibrio cholerae*.

#### 4. Respiratory Tract Specimens (Sputum and Swabs)
*   **Effect of Delay:** Cotton swabs contain fatty acids that can inhibit the growth of sensitive respiratory pathogens like *[[Bordetella pertussis]]*. Drying out of swabs also reduces the yield of *[[Streptococcus pyogenes]]* and *[[Corynebacterium diphtheriae]]*. 
*   **Mitigation:** 
    *   Use synthetic swabs (e.g., Dacron or calcium alginate) instead of cotton.
    *   For *Bordetella pertussis*, use *charcoal-impregnated swabs* and transport in *Amies medium* or *modified Stuart's medium*.
    *   For *Streptococcus pyogenes*, use *Pike's transport medium*.

#### 5. Anaerobic Specimens (Pus, Aspirates, Tissue bits)
*   **Effect of Delay:** Even brief exposure to oxygen can kill strict anaerobes such as *Bacteroides fragilis* and *Clostridium species*. Swabs are generally unacceptable for anaerobic culture because they expose the sample to oxygen and drying.
*   **Mitigation:** Aspirate the specimen (pus/fluid) into an airtight syringe, plunge the needle into a sterile rubber cork, and transport immediately. Alternatively, immediately place tissue bits or exudates into *Robertson's cooked meat broth* (RCM) or *thioglycolate broth* for transit.

#### 6. Genital Swabs
*   **Effect of Delay:** *[[Neisseria gonorrhoeae]]* is exceptionally sensitive to drying and temperature fluctuations. 
*   **Mitigation:** Transport using *Stuart's transport medium*, *Amies medium* with charcoal, or plate directly at the bedside onto commercial transport systems like the *JEMBEC system* or *Gono-Pak system*.

---

### Summary of Transport Media for Delayed Processing

| Specimen/Pathogen | Recommended Transport Media/Method | Purpose of Medium |
| :--- | :--- | :--- |
| **Vibrio cholerae** | *Venkatraman-Ramakrishnan medium* (VR), *Cary-Blair medium*, *Alkaline peptone water* | Maintains high alkaline pH to favor Vibrio survival while inhibiting normal flora. |
| **[[Gram Negative Bacilli infections#Shigella species\|Shigella species]]** | *Sach's buffered glycerol saline*, *Cary-Blair medium* | Buffers fecal acidity to prevent the death of fragile *Shigella* bacilli. |
| **Streptococcus pyogenes** | *Pike's transport medium* | Preserves the viability of the organism from throat swabs. |
| **Bordetella pertussis** | *Amies medium* with charcoal, *Stuart's medium* | Charcoal neutralizes inhibitory fatty acids present in the swab/specimen. |
| **Neisseria gonorrhoeae** | *Stuart's medium*, *Amies medium*, *JEMBEC system* | Prevents drying and maintains viability of fastidious gonococci. |
| **Anaerobic bacteria** | *Robertson's cooked meat broth*, *Thioglycolate broth*, Airtight syringe | Provides a completely oxygen-free environment. |
| **Urine** | Refrigeration at 4°C or addition of *boric acid* | Prevents multiplication of commensals to maintain true colony count. |

---

> [!warning] Diagram Alert
> Flowchart showing the fate of various clinical specimens during delayed transport and corresponding preservation methods (e.g., CSF kept at 37°C, Urine refrigerated, Feces into Cary-Blair medium, Anaerobes into RCM broth)

---

**Mnemonic to Remember Fastidious Pathogens Killed by Cold/Refrigeration:**
**SHIN**
**S** - *Streptococcus pneumoniae*
**H** - *Haemophilus influenzae*
**I** - *[[Influenza virus]]* (Though viral, fits the fastidious respiratory profile)
**N** - *Neisseria meningitidis* & *Neisseria gonorrhoeae*
*(Never refrigerate CSF or genital swabs if these are suspected!)*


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
