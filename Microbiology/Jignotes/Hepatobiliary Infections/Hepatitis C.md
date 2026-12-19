---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 532
---

# Hepatitis C

### Virology and Morphology
* **Taxonomy**: Belongs to the family Flaviviridae, genus *Hepacivirus*.
* **Structure**: The virus is spherical, approximately 60 nm in size, and possesses a lipid [[HIV infection of T cell#Viral Envelope|viral envelope]].
* **Genome**: Contains a positive-sense single-stranded RNA (ssRNA) genome.
* **Viral Proteins**: 
  * *Structural Proteins*: Consists of a nucleocapsid core protein (C) and two envelope glycoproteins (E1 glycoprotein and E2 glycoprotein).
  * *Nonstructural Proteins*: Includes six proteins (NS1/p7, NS2, NS3, NS4A, NS4B, NS5A, and NS5B), with p7 functioning as an ion channel.
* **Genetic Diversity**: The virus displays tremendous genetic heterogeneity with six recognized genotypes. The high mutation rate, especially in the gene coding for the E2 glycoprotein, allows emergent mutant strains to escape the host's humoral immunity.
* **Genomic Integration**: Unlike oncogenic DNA viruses, the HCV RNA genome is neither reverse-transcribed nor integrated into the host chromosome.

> [!warning] Diagram Alert
> Schematic structure of Hepatitis C virus showing the lipid envelope, E1 and E2 glycoprotein spikes, and the central nucleocapsid containing the positive-sense ssRNA genome

### Epidemiology and Transmission
* **Incubation Period**: Ranges from 15 to 160 days, with an average of 50 days.
* **Parenteral/Blood-borne Transmission** (Most common): Infection is primarily acquired through contaminated blood. High-risk groups include individuals with a history of intravenous drug use, hemodialysis patients, and tattoo recipients. Due to modern screening, transfusion-associated hepatitis is now rare.
* **Sexual Contact**: Can be transmitted sexually, though this occurs less frequently than with Hepatitis B.
* **Vertical Transmission**: Transmission from an infected mother to her infant can occur.

### Pathogenesis
* **Site of Replication**: Viral replication primarily occurs in the [[Bilirubin Metabolism|hepatocytes]] of the liver, as well as in mononuclear cells like [[lymphocytes]] and [[macrophages]].
* **Mechanism of Injury**: Destruction of liver cells is mediated both by the direct cytopathic effects of viral gene products and by the host immune response, specifically through the action of cytotoxic T lymphocytes.
* **Oncogenesis**: Although it is an RNA virus that does not integrate into host DNA, chronic HCV infection strongly predisposes the patient to [[hepatocellular carcinoma]]. Specific alleles of the HCV core gene are strongly associated with tumor development and [[Interferons|interferon]] treatment failures.

### Clinical Manifestations
* **Acute Hepatitis**: The majority of initial infections are subclinical or asymptomatic. Only about 25% of infected individuals present with acute symptomatic hepatitis, which typically includes [[jaundice]].
* **Chronic Infection**: A significant proportion of HCV infections fail to clear and progress to chronic hepatitis and cirrhosis.
* **Malignancy**: Chronic infection can progress to hepatocellular carcinoma many years after the primary infection, even in the absence of pre-existing cirrhosis.
* **Co-infection**: Concomitant chronic infection with Hepatitis B virus (HBV) results in more severe disease. HCV also commonly co-infects patients with [[Human immunodeficiency virus]] (HIV).

**Mnemonic:**
Remember the **"4 C's"** of Hepatitis **C**: **C**hronic infection, **C**irrhosis, **C**arcinoma, and **C**arrier state.

### Laboratory Diagnosis

| Diagnostic Method | Target / Marker Detected | Clinical Utility |
| :--- | :--- | :--- |
| **Serology (Screening)** | Anti-HCV antibodies | Uses [[Enzyme-Linked Immunosorbent Assay\|ELISA]] to detect antibodies that react against a combination of recombinant viral proteins (e.g., C33c, C22-3, NS5). |
| **Molecular Methods** | HCV RNA | Uses Reverse transcription polymerase chain reaction ([[Dengue\|RT-PCR]]) to definitively detect and quantify viral nucleic acid. |

*   **Monitoring**: While viral load quantification is not a reliable marker of disease severity or prognosis, it is highly useful in predicting and monitoring the patient's response to antiviral therapy.

### Treatment and Prevention
* **Pharmacotherapy**:
  * The classic treatment of choice is combination therapy with Pegylated interferon plus [[Ribavirin]]. Treatment should be continued for 24 weeks, achieving a sustained response rate of up to 50% in chronic patients.
  * Newer direct-acting antiviral regimens include combinations such as [[Sofosbuvir]] plus [[Velpatasvir]].
* **Prevention**:
  * **No Vaccine**: There is currently no effective vaccine available for Hepatitis C due to the high genetic diversity and mutation rate of the E2 protein.
  * **Prophylaxis**: Prevention relies entirely on general measures such as strict screening of the blood supply and adopting safe injection practices.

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
