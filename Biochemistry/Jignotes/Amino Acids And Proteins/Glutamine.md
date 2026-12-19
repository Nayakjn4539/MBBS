---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 80
---
# Glutamine

### Chemistry and Classification
Glutamine (Gln, Q) is a biologically crucial, polar uncharged amino acid. It is the **δ-amide of [[glutamic acid]]** (or α-aminoglutaric acid) and acts as the body's primary storehouse and transporter of [[ammonia]].

*   **Nutritional Class:** Non-essential amino acid (can be synthesized in the human body).
*   **Metabolic Fate:** Purely a glucogenic amino acid (catabolized to alpha-ketoglutarate, an intermediate of the [[Citric Acid Cycle|TCA cycle]]).
*   **Blood Concentration:** It is the most abundant free amino acid in the blood, comprising roughly 18% to 25% of the total free amino nitrogen (normal plasma level ranges from 6 to 12 mg/dL or 8 mg/dL on average).

> [!warning] Diagram Alert
> Chemical structure of Glutamate conversion to Glutamine, highlighting the addition of the amide nitrogen

---

### Synthesis and Degradation 
The balance of glutamine in the body revolves around two functionally opposite, key enzymes: Glutamine synthetase and Glutaminase.

#### 1. Synthesis (Ammonia Trapping)
Ammonia is highly toxic, especially to the brain. Intracellular ammonia is immediately trapped by combining with glutamate to form glutamine.
*   **Enzyme:** Glutamine synthetase (a mitochondrial enzyme).
*   **Reaction:** Glutamate + NH4+ + [[Adenosine Triphosphate|ATP]] → Glutamine + ADP + Pi.
*   **Significance:** This is a unidirectional, energy-requiring reaction that represents the **first line of defense** for ammonia detoxification in extrahepatic tissues (especially the brain and skeletal muscle). 

#### 2. Degradation (Ammonia Release)
Once transported to the liver or kidneys, glutamine is broken down to release free ammonia for excretion.
*   **Enzyme:** Glutaminase.
*   **Reaction:** Glutamine + H2O → Glutamate + NH3.
*   **Significance:** The free ammonia enters the [[Urea cycle]] in the liver to form non-toxic urea, or it is directly excreted into the urine by the kidneys.

| Feature | Glutamine synthetase | Glutaminase |
| :--- | :--- | :--- |
| **Action** | Synthesizes glutamine (traps ammonia) | Hydrolyzes glutamine (releases ammonia) |
| **Energy Requirement** | Requires ATP | ATP-independent |
| **Tissue Distribution** | Widespread (Brain, Muscle, Liver) | Primarily Liver, Kidneys, and Intestines |
| **Physiological Goal** | Detoxification of tissue ammonia | Provision of ammonia for urea or renal excretion |

---

### Metabolic Functions and Roles
Glutamine is a highly versatile amino acid. Its functions can be remembered easily using a mnemonic:

> **Mnemonic: N-A-N-C-Y** loves Glutamine!
> *   **N** - **N**itrogen Transport
> *   **A** - **A**cid-Base Balance
> *   **N** - **N**ucleotide Biosynthesis
> *   **C** - **C**onjugation Reactions
> *   **Y** - **Y**ields Energy (Fuel)

#### 1. Non-Toxic Nitrogen Transport
*   Ammonia produced in most peripheral tissues (including the brain) is highly toxic and cannot be transported freely in the blood.
*   It is temporarily stored and safely transported to the liver and kidneys in the form of glutamine. 

#### 2. Role in Acid-Base Balance
*   During prolonged fasting or [[metabolic acidosis]] (e.g., due to high [[ketone bodies]]), the kidneys vastly increase their uptake of glutamine.
*   Renal glutaminase acts on glutamine to release free ammonia (NH3).
*   This NH3 picks up protons (H+) from the blood to form ammonium ion (NH4+), which is excreted in the urine. 
*   This mechanism effectively reduces the acid load in the body and conserves bicarbonate.

#### 3. Nucleotide Biosynthesis
Glutamine is the chief donor of nitrogen atoms for the synthesis of both purines and pyrimidines:
*   **Purine synthesis:** Donates nitrogen atoms at positions **N3 and N9**. It is also responsible for the amination of Xanthosine monophosphate (XMP) to form Guanosine monophosphate (GMP) via GMP-synthetase.
*   **Pyrimidine synthesis:** Donates the nitrogen atom at position **N3**. In the cytosol, the amide nitrogen of glutamine is used by Carbamoyl phosphate synthetase II (CPS II) to synthesize carbamoyl phosphate for the pyrimidine ring.

#### 4. Conjugation Reactions
*   **Amino Sugars:** Glutamine donates its amide nitrogen for the synthesis of amino sugars (e.g., formation of glucosamine-6-phosphate from Fructose-6-phosphate). 
*   **Detoxification:** In humans and primates, glutamine conjugates with phenylacetic acid to form phenylacetyl glutamine, which is safely excreted in the urine. *(This compound gives the characteristic "mousy odor" to the urine of patients with [[Phenylketonuria]]).*

#### 5. Preferred Metabolic Fuel
*   While the brain relies on glucose and ketones, glutamine is the preferred metabolic fuel for rapidly dividing cells such as [[Absorption of Carbohydrates|enterocytes]] (intestinal mucosal cells) and cells of the immune system (e.g., [[lymphocytes]] and [[macrophages]]).

---

### Clinical and Applied Biochemistry

#### Hyperammonemia and Hepatic Encephalopathy
In patients with compromised liver function (e.g., cirrhosis or hepatitis) or urea cycle defects, ammonia accumulates in the blood and readily crosses the Blood-Brain Barrier.
*   **Mechanism of Brain Toxicity:** The brain attempts to detoxify the excess ammonia by aggressively driving the Glutamine synthetase reaction:
    1.  First, alpha-ketoglutarate is reductively aminated to glutamate (depleting a critical TCA cycle intermediate, heavily impairing cellular ATP production).
    2.  Second, glutamate traps another ammonia to form massive amounts of glutamine.
*   **Cerebral Edema:** Because glutamine is osmotically active, its massive accumulation draws water into the astrocytes, leading to cellular swelling and severe [[cerebral edema]]. 
*   **Diagnostic Marker:** Estimation of **CSF Glutamine** (normally 6 to 14 mg/dL) acts as an excellent indirect marker of hepatic encephalopathy. In hepatic coma, levels can skyrocket to 30–54 mg/dL or higher.

#### The Starve-Feed Cycle
*   During prolonged fasting or starvation, muscle protein is broken down. The carbon skeletons are used for energy, and the amino groups are safely shuttled out.
*   The skeletal muscles primarily release two amino acids into the circulation during fasting: **[[Alanine]]** (for the [[Glucose-alanine cycle]]) and **Glutamine** (destined for the kidneys for acid-base compensation or the intestines for fuel).

#### Therapeutic Applications
*   **Nitrogen Scavenging Drugs:** In patients with Urea cycle disorders, drugs like phenylbutyrate are administered. It converts to phenylacetate, which covalently conjugates with glutamine to form phenylacetyl glutamine. This complex is excreted by the kidneys, effectively clearing 2 nitrogen atoms per molecule and reducing systemic ammonia.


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
