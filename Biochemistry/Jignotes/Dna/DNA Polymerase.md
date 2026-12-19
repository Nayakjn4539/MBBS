---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 727
---

# DNA Polymerase

### Overview of DNA Polymerase

DNA polymerase is a crucial group of enzymes responsible for the synthesis of new DNA strands during [[DNA replication]] and the correction of errors during DNA repair. These enzymes catalyze the sequential addition of deoxyribonucleotides (dNTPs) to a growing polynucleotide chain.

**Key Functional Characteristics:**
*   **Direction of Synthesis:** All DNA polymerases synthesize the new DNA strand strictly in the **5' $\rightarrow$ 3' direction**.
*   **Template Requirement:** They require a single-stranded DNA template to dictate the sequence of the newly synthesized strand via complementary base pairing.
*   **Primer Requirement:** They cannot initiate DNA synthesis *de novo*. They require a pre-existing RNA primer (synthesized by primase) that provides a free **3'-OH group** to which the first nucleotide can be added. 
*   **Exonuclease Activity:** Many DNA polymerases possess exonuclease activity for error correction and primer removal.
    *   ***3' $\rightarrow$ 5' Exonuclease Activity:*** Known as **proofreading activity**. It allows the enzyme to step back, remove a mismatched base, and replace it with the correct one.
    *   ***5' $\rightarrow$ 3' Exonuclease Activity:*** Primarily used for the removal of the RNA primer and in certain DNA repair mechanisms.

> [!warning] Diagram Alert
> Diagram of a replication fork showing leading and lagging strands, DNA polymerase synthesizing in the 5 to 3 direction, and exonuclease proofreading action

---

### Prokaryotic DNA Polymerases

In bacteria like *E. coli*, there are five major types of DNA polymerases, with Pol I, II, and III being the most fundamentally understood in replication and repair.

#### 1. DNA Polymerase I (Kornberg's Enzyme)
*   **Functions:** Majorly acts as a DNA repair enzyme, removes RNA primers, and fills the resulting gaps with DNA.
*   **Exonuclease Activity:** It is unique among prokaryotic polymerases as it possesses **both** 3' $\rightarrow$ 5' (proofreading) and 5' $\rightarrow$ 3' (primer removal) exonuclease activities. 
*   **Klenow Fragment:** When the 5' $\rightarrow$ 3' exonuclease domain is enzymatically cleaved from DNA Polymerase I, the remaining large functional fragment is called the Klenow fragment. It retains polymerization and proofreading activities and is widely used in [[recombinant DNA technology]].

#### 2. DNA Polymerase II
*   **Functions:** Primarily involved in DNA repair and damage bypass. It serves as a backup enzyme for replication.
*   **Exonuclease Activity:** Possesses 3' $\rightarrow$ 5' proofreading activity.

#### 3. DNA Polymerase III
*   **Functions:** The **principal replication enzyme** in bacteria. It is responsible for the highly processive synthesis of both the leading strand and the Okazaki fragments on the lagging strand.
*   **Structure:** It is a multimeric [[Enzyme|holoenzyme]] complex containing core domains ($\alpha, \epsilon, \theta$ subunits) and a clamp-loading complex ($\beta$ sliding clamp) that ensures high processivity (speed and sustained attachment).
*   **Exonuclease Activity:** Possesses strong 3' $\rightarrow$ 5' proofreading activity to ensure high replication fidelity.

#### 4. DNA Polymerase IV and DNA Polymerase V
*   **Functions:** Involved in error-prone translesion DNA synthesis and damage bypass during the SOS response (a response to extensive DNA damage). They lack proofreading ability.

| Enzyme | Primary Function | 3' $\rightarrow$ 5' Exonuclease (Proofreading) | 5' $\rightarrow$ 3' Exonuclease (Primer Removal) |
| :--- | :--- | :---: | :---: |
| **DNA Polymerase I** | Primer removal, gap filling, DNA repair | Yes | Yes |
| **DNA Polymerase II** | DNA repair, damage bypass | Yes | No |
| **DNA Polymerase III** | Main replicative enzyme (Leading & Lagging strands) | Yes | No |
| **DNA Polymerase IV & V** | Translesion synthesis (SOS repair) | No | No |

---

### Eukaryotic DNA Polymerases

Mammalian cells possess a more complex set of polymerases, conventionally named with Greek letters ($\alpha, \beta, \gamma, \delta, \epsilon$). 

#### 1. DNA Polymerase $\alpha$ (Alpha)
*   **Functions:** Involved in the **initiation of DNA synthesis**. 
*   **Special Feature:** It contains intrinsic **primase activity**. It synthesizes a short RNA primer followed by a short segment of DNA before dissociating. It is essential for initiating the leading strand and each Okazaki fragment on the lagging strand.
*   **Proofreading:** Lacks 3' $\rightarrow$ 5' exonuclease activity.

#### 2. DNA Polymerase $\beta$ (Beta)
*   **Functions:** Exclusively dedicated to **DNA repair**, specifically [[base excision repair]] (gap filling).
*   **Proofreading:** Lacks 3' $\rightarrow$ 5' exonuclease activity.

#### 3. DNA Polymerase $\gamma$ (Gamma)
*   **Functions:** Responsible for the replication and repair of **[[mitochondrial DNA]]**.
*   **Proofreading:** Possesses 3' $\rightarrow$ 5' exonuclease activity.

#### 4. DNA Polymerase $\delta$ (Delta)
*   **Functions:** The primary enzyme for the elongation of the **lagging strand** (synthesizing the bulk of Okazaki fragments). It works in conjunction with the sliding clamp protein PCNA (Proliferating Cell Nuclear Antigen).
*   **Proofreading:** Possesses strong 3' $\rightarrow$ 5' exonuclease activity.

#### 5. DNA Polymerase $\epsilon$ (Epsilon)
*   **Functions:** The primary enzyme for the continuous synthesis of the **leading strand**. It is also involved in [[nucleotide excision repair]] and base excision repair.
*   **Proofreading:** Possesses strong 3' $\rightarrow$ 5' exonuclease activity.

| Eukaryotic Polymerase | Primary Cellular Function | Proofreading (3' $\rightarrow$ 5') | Primase Activity |
| :--- | :--- | :---: | :---: |
| **DNA Polymerase $\alpha$** | Initiation of synthesis, primes Okazaki fragments | No | Yes |
| **DNA Polymerase $\beta$** | Base excision repair | No | No |
| **DNA Polymerase $\gamma$** | Mitochondrial DNA replication | Yes | No |
| **DNA Polymerase $\delta$** | Lagging strand elongation | Yes | No |
| **DNA Polymerase $\epsilon$** | Leading strand elongation, DNA repair | Yes | No |

---

### Easy to Remember Mnemonic for Eukaryotic DNA Polymerases

Use the mnemonic **"A B G D E"** to recall their specific functions:
*   **A**lpha $\rightarrow$ **A**wakes the process (Initiation/Primase activity)
*   **B**eta $\rightarrow$ **B**ase excision repair (DNA repair)
*   **G**amma $\rightarrow$ **G**randma's DNA (Mitochondrial DNA is inherited maternally)
*   **D**elta $\rightarrow$ **D**iscontinuous strand (Lagging strand)
*   **E**psilon $\rightarrow$ **E**xtends continuously (Leading strand)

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
