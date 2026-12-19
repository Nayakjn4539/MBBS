---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 171
---

# Diclofenac

Diclofenac is a highly potent and widely used NSAID (Nonsteroidal Anti-Inflammatory Drug) known for its robust analgesic, antipyretic, and anti-inflammatory properties. 

#### Classification and Chemistry
* Chemically, it is a phenylacetic acid derivative. 
* Clinically and pharmacologically, it is often classified as an acetic acid derivative due to its preferential inhibitory activity on cyclooxygenase-2 (COX-2), which closely resembles the selectivity profile of the targeted COX-2 inhibitor [[celecoxib]].

#### Mechanism of Action
Diclofenac functions by inhibiting the cyclooxygenase enzyme pathway. Although it is a non-selective inhibitor, it exerts a preferential block on COX-2 over COX-1.

> [!warning] Diagram Alert
> Flowchart showing the arachidonic acid cascade, specifically highlighting diclofenac blocking the cyclooxygenase pathway and predominantly suppressing COX-2 mediated prostaglandin synthesis in inflamed tissues

#### Pharmacokinetics (ADME)

| Pharmacokinetic Phase | Description |
| :--- | :--- |
| **Absorption** | Well absorbed following oral administration but undergoes extensive first-pass metabolism, leading to an overall systemic bioavailability of approximately 50%. |
| **Distribution** | Highly bound to [[plasma proteins]] (99%). A significant clinical feature is its ability to accumulate in synovial fluid; consequently, its pharmacological activity outlasts its short plasma half-life (1 to 2 hours). |
| **Metabolism** | Extensively metabolized in the liver by the cytochrome P450 system (specifically the CYP2C subfamily, including CYP2C9 and CYP3A4) into 4-hydroxydiclofenac (the principal metabolite) and other hydroxylated forms. |
| **Excretion** | Eliminated through urine (65%) and [[bile]] (35%) primarily in the form of glucuronide conjugates and sulfate conjugates. |

#### Clinical Indications and Dosages
Diclofenac is available in multiple formulations tailored to varied clinical presentations:

1. **Systemic Administration:**
   * **Indications:** Long-term symptomatic relief in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[osteoarthritis]], and [[ankylosing spondylitis]]. It is also used for acute pain, primary dysmenorrhea, and acute [[migraine]] attacks.
   * **Dosage:** Orally administered at 50 mg three times a day or 75 mg twice daily. It is also available as a 75 mg intramuscular injection.
   * *Clinical Pearl:* Available as an oral combination with [[misoprostol]] (a prostaglandin E1 analogue) to maintain efficacy while significantly reducing the risk of gastrointestinal ulcers and erosions.

2. **Topical Administration:**
   * **Indications:** A 1% topical gel or transdermal patch is used for localized pain from minor strains, sprains, and bruises. A 3% gel formulation is specifically indicated for [[actinic keratosis]].

3. **Ophthalmic Administration:**
   * **Indications:** 0.1% eye drops are utilized to manage ocular inflammatory conditions (such as postoperative inflammation post-cataract extraction) and to relieve pain and photophobia associated with corneal refractive surgery.

#### Adverse Effects and Contraindications

To easily remember the adverse effects and precautions of Diclofenac, use the mnemonic **LIVER**:
* **L** - **Liver enzymes** are transiently elevated in ~15% of patients; severe liver injury and hepatitis can occur, requiring monitoring of [[Alanine transaminase|transaminases]] during the first 8 weeks.
* **I** - **Ischemic cardiovascular events** risk is increased (including [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]]), matching the risk profile of COX-2 selective inhibitors.
* **V** - **Visceral ulcers** and gastrointestinal adverse effects (like dyspepsia and erosions) appear in about 20% of patients.
* **E** - **[[Edema]]**, fluid retention, and renal function impairment.
* **R** - **Rashes** and **Reproductive contraindications**; it is strictly not recommended for use in children, nursing mothers, and pregnant women.

**Ecological Toxicology Note:**
Residual amounts of diclofenac in the carcasses of treated cattle proved to be uniquely and fatally toxic to the vulture population in the Indian subcontinent, leading to a catastrophic ecological decline of these birds.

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
