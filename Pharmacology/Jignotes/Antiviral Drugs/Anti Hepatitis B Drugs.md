---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1102
---
# Anti Hepatitis B Drugs

### Overview of Hepatitis B Virus (HBV) Infection
Hepatitis B virus (HBV) is a small, enveloped DNA virus that uniquely utilizes reverse transcription for replication. Upon infecting a hepatocyte via the sodium taurocholate cotransporting peptide (NTCP) receptor, the viral genome enters the nucleus and forms covalently closed circular DNA (cccDNA). The cccDNA integrates into host chromosomal DNA, establishing a permanent infection. 

Because current medications cannot eradicate cccDNA, a complete cure is rarely possible. The primary goal of therapy is a **functional cure**, which involves:
*   Maximal suppression of HBV DNA replication
*   Seroconversion from [[Hepatitis B|HBeAg]] to anti-HBe antibodies
*   Prevention of disease progression to [[Primary Biliary Cirrhosis|liver cirrhosis]] and [[hepatocellular carcinoma]]
*   Normalization of hepatic transaminases (e.g., alanine aminotransferase)

> [!warning] Diagram Alert
> Flowchart illustrating the Hepatitis B virus life cycle from attachment to the NTCP receptor, entry, formation of cccDNA in the nucleus, reverse transcription, and the specific sites of action for Nucleoside/Nucleotide analogues and Interferons.

---

### Classification of Anti-Hepatitis B Drugs
Drugs used to treat chronic hepatitis B are broadly divided into two categories: **Immunomodulators** and **Oral Antiviral Agents** (Nucleoside/Nucleotide Reverse Transcriptase Inhibitors, NRTIs).

| Drug Class | Key Characteristics | Examples |
| :--- | :--- | :--- |
| **[[Interferons]]** | Parenteral (SC) administration, finite duration of treatment, immunomodulatory effects, no viral resistance. | Pegylated interferon alfa (PegIFN-α) |
| **Nucleoside/Nucleotide Analogues** | Oral administration, indefinite/long-term treatment, directly inhibit viral replication, high tolerability, varying barriers to resistance. | [[Tenofovir]], [[Entecavir]], [[Lamivudine]], Adefovir, [[Telbivudine]] |

---

### First-Line Therapies
Current guidelines recommend initiating therapy with agents that have high efficacy and a high barrier to viral resistance.

#### 1. Pegylated Interferon Alfa (PegIFN-α)
*   **Mechanism of Action:** These are potent cytokines that bind to host cell receptors, initiating a cascade that possesses antiviral, immunomodulatory, and antiproliferative effects. The attachment of a large inert polyethylene glycol (PEG) molecule (pegylation) slows absorption and decreases clearance, allowing for once-weekly dosing.
*   **Advantages:** Finite duration of therapy (usually 48 weeks) and absence of viral resistance.
*   **Adverse Effects:** Flu-like symptoms (fever, chills, myalgias), myelosuppression, fatigue, weight loss, and neurotoxicity (characterized by severe depression or behavioral disturbances).

#### 2. Tenofovir 
A nucleotide analogue of adenosine monophosphate with broad-spectrum activity against viral DNA polymerases. It is available as two prodrugs: Tenofovir disoproxil fumarate (TDF) and Tenofovir alafenamide (TAF).
*   **Mechanism of Action:** Sequentially phosphorylated by host cellular kinases to its active triphosphate form. It competitively inhibits HBV DNA polymerase (and HIV reverse transcriptase) and incorporates into viral DNA to cause chain termination.
*   **TDF vs. TAF:** Tenofovir alafenamide (TAF) circulates largely as an uncleaved prodrug and is concentrated intracellularly before activation. This results in much lower circulating concentrations of active tenofovir compared to TDF, leading to a significantly reduced risk of nephrotoxicity and bone mineral density loss ([[osteoporosis]]).
*   **Adverse Effects:** Nausea, rash, diarrhea. Sudden discontinuation can result in severe hepatitis flares.

#### 3. Entecavir
*   **Mechanism of Action:** A guanosine analogue that must be phosphorylated to its active triphosphate form. It potently inhibits all three activities of the HBV polymerase (base priming, reverse transcription of the negative strand, and synthesis of the positive strand).
*   **Clinical Utility:** Highly potent with a very high barrier to resistance. Preferred first-line agent alongside Tenofovir. 
*   **Adverse Effects:** Generally well tolerated. Rare risk of [[Metabolic Acidosis|lactic acidosis]] and severe [[Chronic Liver Disease|hepatomegaly]] with hepatic steatosis (a class effect of NRTIs).

> **Mnemonic for First-Line HBV Drugs:**
> **"PET"** the liver to keep it healthy!
> **P** = **P**egylated Interferon alfa
> **E** = **E**ntecavir
> **T** = **T**enofovir (TAF/TDF)

---

### Alternative / Second-Line Agents
These older agents are no longer recommended as first-line monotherapy due to lower efficacy or a high propensity for developing viral resistance.

#### 1. Lamivudine
*   **Mechanism of Action:** A cytosine analogue that inhibits HBV DNA polymerase and HIV reverse transcriptase. 
*   **Drawbacks:** It has a very low barrier to resistance. The M184V mutation in the viral polymerase causes rapid emergence of resistance (up to 70% of patients within 1–5 years). 
*   **Important Note:** Do not abruptly discontinue in co-infected patients due to the risk of rebound viraemia and severe hepatitis flares.

#### 2. Adefovir Dipivoxil
*   **Mechanism of Action:** An acyclic nucleotide analogue of adenosine monophosphate.
*   **Drawbacks:** High incidence of nephrotoxicity at higher doses. Frequently causes asthenia. It is now mainly reserved for patients who develop Lamivudine resistance, though Tenofovir is strongly preferred.

#### 3. Telbivudine
*   **Mechanism of Action:** A thymidine analogue.
*   **Adverse Effects:** Associated with elevated [[creatine kinase]] levels and an increased risk of [[Muscular Dystrophy|myopathy]]. 

---

### Investigational & Future Therapies
Since current drugs cannot clear cccDNA, new therapeutic targets are under advanced clinical development to achieve a definitive cure for HBV:
1.  **Entry Inhibitors:** Bulevirtide (irreversibly binds to the NTCP receptor, blocking viral entry).
2.  **Capsid Assembly Inhibitors:** Destabilize the assembly of HBcAg (hepatitis B core antigen), leading to aberrant capsids devoid of genetic material.
3.  **RNA Interference (RNAi):** Compounds that silence mRNA produced by cccDNA (e.g., ARO-HBV).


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
