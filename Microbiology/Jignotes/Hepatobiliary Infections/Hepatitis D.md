---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 533
---

# Hepatitis D

### General Properties and Morphology
Hepatitis D virus (HDV), also known as the delta agent, is a unique, highly defective virus that requires co-infection with Hepatitis B virus (HBV) to survive and replicate. 

*   **Taxonomy:** HDV is taxonomically unclassified, though it structurally resembles a viroid. It is placed in its own floating genus, *Deltavirus*.
*   **Size and Shape:** It is a very small, spherical virus measuring approximately 35 nm in diameter.
*   **Genome:** The viral genome consists of a circular, single-stranded, negative-sense RNA.
*   **Nucleoprotein Core:** The RNA genome is complexed with a single virus-encoded protein called the hepatitis delta antigen (HDAg).
*   **Viral Envelope:** The outer envelope is entirely composed of HBV-coded [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] ([[Hepatitis B|HBsAg]]). HDV is completely dependent on HBV to provide this envelope protein for the packaging and transmission of infectious HDV particles.

> [!warning] Diagram Alert
> Diagram illustrating the structure of Hepatitis D virus, showing the circular RNA genome bound to delta antigen, surrounded by a lipid envelope embedded with HBsAg proteins derived from Hepatitis B virus

### Pathogenesis and Viral Replication
Because HDV is a defective virus, it cannot cause infection independently; it exists in nature only in association with HBV.
*   **Attachment and Entry:** HDV utilizes the HBsAg envelope to attach to and enter susceptible [[Bilirubin Metabolism|hepatocytes]].
*   **Replication:** Once inside the [[nucleus]], the HDV RNA genome is replicated and transcribed by host cellular enzymes. The host RNA polymerase specificity is likely modified by complexing with the delta antigen.
*   **Assembly:** This phase of genome replication is independent of HBV; HBV's only helper function is to supply the HBsAg necessary to assemble the viral envelope and release the mature virion.
*   **Tissue Damage:** Liver damage is pathologically similar to other viral hepatitides, but the presence of HDV typically induces more extensive and severe hepatic necrosis than HBV infection alone. 

### Epidemiology and Transmission
Globally, about 15 million people are infected with HDV (roughly 5% of the 350 million HBV carriers). 
*   **Endemicity:** Highly endemic in Mediterranean countries (Northern Africa, Southern Europe, Middle East). Surprisingly, it is not highly prevalent in Southeast Asia (including India), despite those regions having the highest numbers of HBV carriers.
*   **Modes of Transmission:** As it exists exclusively with HBV, it shares the same transmission routes.
    *   **Parenteral Route (Blood):** Most common mode. High-risk groups include intravenous drug abusers, hemodialysis patients, and individuals receiving clotting-factor concentrates.
    *   **Sexual Contact:** Less frequent than HBV or [[Human immunodeficiency virus]] (HIV).
    *   **Vertical Transmission (Mother-to-child):** Documented, but less common.

### Clinical Manifestations
The incubation period ranges from 30 to 180 days (average 60-90 days), and the disease onset is typically insidious. HDV infections occur in two distinct clinical patterns based on the timing of HBV exposure: Coinfection and Superinfection. 

#### 1. Coinfection (Simultaneous Primary Infection)
This occurs when an individual is infected with both HBV and HDV at the same time.
*   **Clinical Course:** Usually presents as an acute disease similar to HBV alone, though there may be two successive episodes of acute hepatitis depending on the relative replication rates of the two viruses. 
*   **Severity:** The risk of fatal fulminant hepatitis is significantly higher than with HBV infection alone.
*   **Prognosis:** The immune system usually clears both viruses. Progression to chronic hepatitis is rare (1-2%).

#### 2. Superinfection 
This occurs when a chronic HBV carrier becomes newly infected with HDV.
*   **Clinical Course:** Presents after a short incubation period as a severe episode of acute hepatitis in a previously asymptomatic or mildly symptomatic HBV carrier.
*   **Prognosis:** Highly likely to progress to chronic HDV infection (>70% of cases).
*   **Complications:** Chronic coinfection with HBV and HDV greatly increases the risk of progression to cirrhosis, [[hepatocellular carcinoma]] (HCC), and death due to liver failure.

**Mnemonic to remember prognosis:** 
* **C**oinfection usually **C**lears. 
* **S**uperinfection causes **S**evere disease and **S**tays (becomes chronic).

| Feature | Coinfection | Superinfection |
| :--- | :--- | :--- |
| **Definition** | Simultaneous infection with HBV and HDV | HDV infection in a chronic HBV carrier |
| **Clinical Presentation** | Acute hepatitis (sometimes biphasic) | Severe acute hepatitis exacerbation |
| **Risk of Fulminant Hepatitis** | High | High |
| **Chronicity** | Rare (1-2%) | Very Common (>70%) |
| **IgM anti-HBc (HBV marker)** | Positive (indicates acute HBV) | Negative (indicates chronic HBV) |
| **IgG anti-HBc (HBV marker)** | Negative initially | Positive |

> [!warning] Diagram Alert
> Flowchart demonstrating the timeline and clinical outcomes of Coinfection (usually leading to resolution) versus Superinfection (usually leading to chronic disease and cirrhosis)

### Laboratory Diagnosis
Diagnosis relies on distinguishing HDV from other forms of [[Acute viral Hepatitis|viral hepatitis]] and determining if the condition is a coinfection or superinfection.

*   **Antigen Detection:** The delta antigen (HDAg) can be detected in the serum during the acute phase of infection.
*   **Antibody Detection:** [[IgM]] antibodies against the delta antigen are detectable in serum using immunological assays. 
*   **Molecular Methods:** The presence of HDV RNA in serum or liver tissue can be detected via reverse transcription polymerase chain reaction (RT-PCR) or hybridization techniques, which serves as a definitive marker of active viral replication.
*   **Differentiating Coinfection vs. Superinfection:**
    *   *Coinfection:* Both IgM anti-HDV and IgM anti-HBc (acute HBV marker) are positive.
    *   *Superinfection:* IgM anti-HDV is positive, but IgM anti-HBc is negative (instead, IgG anti-HBc is positive, indicating chronic HBV).

### Treatment and Prevention
*   **Treatment:** There is no highly effective specific antiviral therapy available for HDV. Treatment often involves pegylated interferon-alpha (with or without [[ribavirin]]), though the response is frequently poor or limited. 
*   **Prevention:** Because HDV strictly depends on HBV, preventing HBV infection effectively prevents HDV infection. 
    *   For uninfected individuals: The recombinant [[Hepatitis B vaccine]] provides total protection against HDV.
    *   For chronic HBV carriers: The HBV vaccine is ineffective; protection can only be achieved by strictly avoiding exposure to HDV-contaminated blood and body fluids.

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
