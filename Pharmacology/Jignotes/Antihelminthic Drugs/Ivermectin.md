---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1220
---

# Ivermectin

**Ivermectin** is a broad-spectrum, highly effective antihelminthic agent derived from the avermectin family. It is extensively used for the treatment of various nematode infections and ectoparasitic infestations. 

#### Mechanism of Action
Ivermectin exerts its anti-parasitic effects by targeting specific ion channels in the nervous and muscle tissues of invertebrates.
*   **Primary Target**: It specifically binds to and activates **glutamate-gated chloride channel receptors** which are found in invertebrate nerve and muscle cells.
*   **Secondary Target**: It also increases **[[gamma-aminobutyric acid]]** (GABA) transmission within the worms.
*   **Resultant Effect**: The binding enhances chloride ion influx, leading to **hyperpolarization** of the neuronal membrane. This causes flaccid paralysis and subsequent death of the parasite.

> [!warning] Diagram Alert
> Flowchart showing Ivermectin binding to glutamate-gated chloride channels leading to chloride influx, hyperpolarization, and subsequent worm paralysis

#### Pharmacokinetics 
The pharmacokinetic profile of Ivermectin makes it suitable for single or infrequent dosing regimens.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Administered orally. Rapidly absorbed, reaching peak plasma levels in 4 to 5 hours. |
| **Distribution** | Widely distributed into various tissues; heavily sequestrated in the liver and fat. Highly bound to plasma proteins (~93%). |
| **CNS Penetration** | Does **not** readily cross the intact **[[Blood-Brain Barrier\|blood-brain barrier]]** in humans. Exclusion from the CNS is mediated by the **P-glycoprotein** efflux pump (encoded by the **ATP-binding cassette sub-family B member 1** or ABCB1 gene). |
| **Metabolism** | Extensively metabolized in the liver by the **CYP3A4** isoenzyme. |
| **Excretion** | Excreted almost entirely in the feces. Virtually no active drug or conjugate appears in the urine. **Dosage reduction is not required in kidney disease**. |
| **Half-life** | Has a long terminal half-life of roughly 48 to 60 hours. |

#### Clinical Indications & Dosing
Ivermectin is widely utilized in tropical medicine and global eradication programs. It is considered the **drug of choice** for several specific parasitic infections:

1. **[[Onchocerciasis]]** (River Blindness): 
   * Given as a single oral dose of 150 to 200 µg/kg every 6 to 12 months for a duration of 5 to 6 years to kill [[Brugia Malayi#Microfilariae|microfilariae]] (it lacks activity against adult worms so it is not curative alone).
2. **[[Strongyloidiasis]]**: Highly effective against *[[Strongyloides stercoralis]]*.
3. **Cutaneous larva migrans**: Rapidly effective.
4. **[[Lymphatic filariasis]]**: Used in combination with [[albendazole]] to control mass transmission in endemic areas.
5. **Ectoparasitic infestations**: Highly effective as a single 0.2 mg/kg dose for **[[scabies]]** and **[[pediculosis]]** (lice).
6. **Other infections**: Effective against **[[Ascariasis]]**.

> **Mnemonic for Ivermectin Uses: "OSCAR"**
> **O**nchocerciasis
> **S**trongyloidiasis / **S**cabies
> **C**utaneous larva migrans
> **A**scariasis
> **R**iver blindness (Onchocerciasis)

#### Adverse Effects
Ivermectin is generally very well tolerated by uninfected individuals. However, rapid parasite destruction can trigger a cascade of inflammatory responses.

* **Direct Drug Effects (Mild)**: Pruritus, giddiness, headache, [[Postural Hypotension|hypotension]], [[tachycardia]], myalgia, arthralgia, [[constipation]], and transient ECG changes.
* **Mazzotti Reaction**: A potentially dangerous systemic inflammatory response syndrome.
    * **Pathophysiology**: Caused by the immune system reacting to the sudden death and degeneration of millions of microfilariae, especially in onchocerciasis.
    * **Symptoms**: High fever, severe headache, dizziness, somnolence, hypotension, [[urticaria]], tender and enlarged [[lymph nodes]], and facial/peripheral [[edema]].
    * **Severity**: Directly proportional to the patient's parasite load.
    * **Management**: Ameliorated by the administration of **antihistamines** or **[[Topical and Systemic Corticosteroids|corticosteroids]]**.

#### Contraindications and Precautions
* **Pregnancy and Lactation**: Avoid use. The drug safety profile is not fully established, and low levels of the drug are secreted in breast milk, posing a risk due to the immature blood-brain barrier in neonates.
* **Pediatrics**: Generally avoided in children weighing less than 15 kg due to concerns regarding an immature blood-brain barrier, though emerging data may suggest safety.
* **Impaired Blood-Brain Barrier**: Contraindicated in patients with active **meningitis** or **[[African trypanosomiasis]]** (sleeping sickness) due to the risk of the drug entering the central nervous system and causing severe neurotoxicity via action on GABA receptors.
* **Co-endemic Areas**: Extreme caution must be exercised during mass drug administration in areas where **loiasis** (Loa loa) is coendemic with onchocerciasis or lymphatic filariasis, due to the risk of severe encephalopathy.
* **Drug Interactions**: Should be avoided in combination with other agents that strongly enhance GABAergic activity.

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
