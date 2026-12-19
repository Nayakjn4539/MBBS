---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 18
---

# Biotransformation - Phase II

### Overview of Phase II Biotransformation

Phase II biotransformation (also known as conjugation reactions) involves the synthetic or anabolic attachment of an endogenous, highly polar molecule to a drug or its Phase I metabolite. 

The primary goal of these reactions is to render the drug molecule more hydrophilic (water-soluble), facilitating its rapid excretion into the urine or [[bile]]. 

To undergo a Phase II reaction, the substrate must possess a suitable "handle"â€”a reactive functional group such as a hydroxyl group ($-OH$), thiol group ($-SH$), or amino group ($-NH_2$)â€”which may be pre-existing or introduced during Phase I metabolism.

While Phase II reactions typically result in pharmacologically inactive products, there are notable exceptions where the conjugated metabolite retains or gains activity (e.g., the active sulphate metabolite of minoxidil, or morphine-6-glucuronide). These reactions predominantly take place in the liver.

> [!warning] Diagram Alert
> flowchart showing the sequential pathway of a lipophilic drug undergoing phase i oxidation exposing a functional group followed by phase ii conjugation producing a hydrophilic excretable metabolite

### Major Phase II Conjugation Pathways

#### 1. Glucuronidation
This is the most common and quantitatively most important Phase II pathway. It involves the transfer of [[glucuronic acid]] to the drug, forming an amide bond, ester bond, or thiol bond.
*   **Enzyme:** [[Bilirubin Metabolism|UDP-glucuronosyltransferase]] (UGT).
*   **Endogenous Donor:** Uridine diphosphate glucuronic acid (UDPGA).
*   **Chemical Reaction:** 
    $\text{Drug-OH} + \text{UDPGA} \xrightarrow{\text{UGT}} \text{Drug-O-Glucuronide} + \text{UDP}$
*   **Drug Examples:** [[Aspirin#Aspirin|Aspirin]], [[Morphine]], [[Paracetamol]].
*   **Physiological Note:** Endogenous substances like [[bilirubin]] and adrenal corticosteroids are also cleared via this pathway. 

#### 2. Sulfation (Sulfate Conjugation)
This pathway is crucial for the metabolism of [[steroid hormones]] and many phenolic drugs.
*   **Enzyme:** Sulphotransferase (SULT).
*   **Endogenous Donor:** $3'\text{-phosphoadenosine-5'-phosphosulfate}$ (PAPS).
*   **Chemical Reaction:** 
    $\text{Drug-OH} + \text{PAPS} \xrightarrow{\text{SULT}} \text{Drug-O-SO}_3^- + \text{PAP}$
*   **Drug Examples:** Paracetamol, Methyldopa.

#### 3. Acetylation
Involves the transfer of an acetyl group to primary amines, hydrazines, or sulfonamides.
*   **Enzyme:** N-acetyltransferase (NAT).
*   **Endogenous Donor:** Acetyl-Coenzyme A ($\text{Acetyl-CoA}$).
*   **Chemical Reaction:** 
    $\text{Drug-NH}_2 + \text{Acetyl-CoA} \xrightarrow{\text{NAT}} \text{Drug-NH-COCH}_3 + \text{CoA-SH}$
*   **Drug Examples:** [[Isoniazid]], [[Dapsone]], [[Sulfonamides]].

#### 4. Methylation
Primarily serves to inactivate endogenous biogenic amines and some drugs.
*   **Enzyme:** Transmethylase (e.g., Catechol-O-methyltransferase).
*   **Endogenous Donor:** [[S-adenosylmethionine]] (SAM).
*   **Chemical Reaction:** 
    $\text{Drug-OH} + \text{SAM} \xrightarrow{\text{Transmethylase}} \text{Drug-O-CH}_3 + \text{S-adenosylhomocysteine}$
*   **Drug Examples:** Adrenaline, [[Dopamine Precursor - Levodopa|Dopamine]].

#### 5. Glutathione (GSH) Conjugation
A vital protective mechanism against highly reactive and toxic electrophilic intermediate metabolites generated during Phase I. 
*   **Enzyme:** Glutathione-S-transferase (GST).
*   **Endogenous Donor:** [[Glutathione]] (a tripeptide of glutamine, cysteine, and glycine).
*   **Chemical Reaction:** 
    $\text{Reactive Electrophile} + \text{GSH} \xrightarrow{\text{GST}} \text{Drug-SG Conjugate}$
*   **Drug Examples:** Detoxification of the highly toxic paracetamol metabolite (NAPQI). 

#### 6. Glycine Conjugation
A minor pathway mainly involving carboxylic acid derivatives.
*   **Enzyme:** Acyl CoA glycine transferase.
*   **Endogenous Donor:** [[Glycine]].
*   **Drug Examples:** [[Aspirin (Acetyl Salicylic Acid)|Salicylates]].

### Summary Table of Phase II Enzymes and Substrates

| Conjugation Reaction | Primary Enzyme | Endogenous Donor | Classic Drug Examples |
| :--- | :--- | :--- | :--- |
| **Glucuronidation** | UDP-glucuronosyltransferase | UDP-Glucuronic acid | Aspirin, Morphine |
| **Acetylation** | N-acetyltransferase | Acetyl-CoA | Isoniazid, Dapsone |
| **Sulfation** | Sulphotransferase | PAPS | Paracetamol, Methyldopa |
| **Methylation** | Transmethylase | SAM | Adrenaline, Dopamine |
| **Glutathione Conj.** | Glutathione-S-transferase | Glutathione | Paracetamol |
| **Glycine Conj.** | Acyl CoA glycine transferase| Glycine | Salicylates |

### Clinical Significance & Pharmacogenetics

**Acetyl transferase polymorphism**
The rate at which humans acetylate drugs is genetically determined and highly polymorphic, heavily dependent on variants in the NAT2 gene. 
*   **Fast Acetylators:** Have the wild-type NAT1 gene and rapid NAT2 alleles. They clear acetylated drugs rapidly, requiring higher or more frequent dosing for therapeutic effect.
*   **Slow Acetylators:** Possess mutant NAT2 gene alleles. They clear these drugs slowly, rendering them highly susceptible to dose-dependent toxicities (e.g., peripheral neuropathy from isoniazid, drug-induced [[systemic lupus erythematosus]]).

> **Mnemonic for Drugs Metabolized by Acetylation (Slow Acetylator Toxicity Risk):**
> **HIPS** Dance
> *   **H** = Hydralazine
> *   **I** = Isoniazid
> *   **P** = [[Procainamide]]
> *   **S** = Sulfonamides / Dapsone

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
