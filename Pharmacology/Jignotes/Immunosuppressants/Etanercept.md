---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1330
---

# Etanercept

Etanercept is a potent biological disease-modifying antirheumatic drug (DMARD) and immunosuppressant primarily used in the management of severe autoimmune and inflammatory conditions. 

#### Mechanism of Action
* **Structural Composition:** Etanercept is a highly engineered recombinant [[fusion protein]]. It is composed of the ligand-binding portion of a human TNFα receptor fused to the Fc portion of human IgG1.
* **Target:** It specifically targets and binds to tumor necrosis factor alpha (TNFα), a primary proinflammatory cytokine.
* **Decoy Receptor Action:** By acting as a soluble "decoy" receptor, it binds to circulating TNFα and completely neutralizes it. 
* **Cellular Effect:** This blockade prevents TNFα from interacting with endogenous TNF receptors on the cell membrane of [[T Cells|T-cells]] and [[macrophages]], thereby halting the downstream inflammatory cascade.
* **Pharmacokinetic Enhancement:** The fusion of the Ig Fc domain to the receptor portion serves a specific kinetic purpose—it drastically extends the half-life of the fusion protein within the bloodstream.

#### Therapeutic Uses (Indications)
It is clinically indicated for the symptom management and structural preservation in several hyperactive immune states:
* **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]** *(Often utilized in combination with [[methotrexate]] for patients who have an inadequate response to methotrexate monotherapy)*
* **[[Ankylosing spondylitis]]**
* **Plaque psoriasis**
* **Psoriatic arthritis**
* **Polyarticular juvenile idiopathic arthritis**

#### Administration and Dosage
* **Route:** Administered via subcutaneous injection (s.c.).
* **Standard Dosing:** Typically given as 25 mg to 50 mg, administered either once or twice weekly depending on the specific disease severity and patient profile. 

#### Adverse Effects and Clinical Concerns
* **Injection-site reactions:** This is the most common adverse effect, affecting more than one-third of treated patients. It clinically presents as local erythema (redness), pruritus (itching), pain, and localized swelling at the puncture site.
* **Infectious Complications:** Due to the inhibition of TNFα—which is critical for mounting immune responses—patients have an increased susceptibility to infections, particularly chest infections and upper respiratory tract infections. 
* **Lack of Immunogenicity:** A clinical advantage of etanercept over other biologicals (like chimeric [[monoclonal antibodies]]) is that the development of neutralizing antibodies (immunogenicity) is rare and generally not a clinical problem.

#### Summary Profile

| Feature | Details |
| :--- | :--- |
| **Drug Class** | Biological DMARD, Immunosuppressant |
| **Molecule Type** | Recombinant fusion protein |
| **Mechanism** | Soluble decoy receptor blocking extracellular TNFα |
| **Primary Route** | Subcutaneous injection |
| **Most Common Side Effect** | Injection-site reactions |

> [!warning] Diagram Alert
> mechanism of action of etanercept showing the fusion protein acting as a soluble decoy receptor binding to circulating TNF-alpha molecules, preventing them from attaching to natural TNF receptors on a target macrophage or T-cell membrane

#### Mnemonic for Etanercept
**"ETANERCEPT intercepts TNF"**
* **E**xtends half-life via the Ig Fc domain
* **T**NF-alpha target (acts as a soluble decoy receptor)
* **A**rthritis treatments (Rheumatoid arthritis, Psoriatic arthritis, [[Juvenile idiopathic arthritis]])
* **N**o significant immunogenicity problems
* **E**rythema and swelling at injection site (most common side effect)
* **R**espiratory infections (increased risk)
* **C**ombination therapy often utilized with methotrexate
* **E**ngineered fusion protein 
* **P**laque psoriasis & Ankylosing s**P**ondylitis
* **T**wice or once weekly subcutaneous injection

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
