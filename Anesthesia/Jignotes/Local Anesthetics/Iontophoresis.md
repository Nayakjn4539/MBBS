---
status: pending
tags: []
subject: Anesthesia
topic: Local Anesthetics
up: 133
---

# Iontophoresis

# Iontophoresis in Local Anesthesia

## Core Concept and Mechanism
* **Definition:** Iontophoresis (also referred to in medical literature as iontophorosis) is an advanced, non-invasive delivery technique categorized under new trends in local anesthesia. 
* **Mechanism of Action:** Following the topical application of a local anesthetic agent, a **low electrical current** or **local heat** is applied directly to the site. 
* **Physiological Goal:** The application of this external energy (current or heat) actively drives the anesthetic molecules across the skin, specifically designed to **quicken the onset** of the sensory block. 

## Clinical Context: The Problem It Solves
To understand why iontophoresis is highly valuable, one must understand the pharmacological barriers of topical anesthesia:
1. **The Anatomic Barrier:** The keratinized layer of intact skin provides a highly effective, tough barrier that stubbornly resists the diffusion of standard topical anesthetics.
2. **The Traditional Solution (and its flaw):** Traditionally, this barrier is bypassed using specialized formulations like EMLA cream (Eutectic Mixture of Local Anesthetics, containing 2.5% lidocaine and 2.5% prilocaine). However, the major clinical limitation of EMLA is its incredibly **slow onset**. 
3. **The Wait Time:** EMLA relies on passive diffusion and requires application under an occlusive dressing for 30 to 60 minutes (often up to an hour) to achieve adequate numbness for simple procedures like IV cannulation.
4. **The Iontophoresis Advantage:** By utilizing an electrical or thermal gradient, iontophoresis forces the anesthetic into the tissue, bypassing the agonizing 60-minute wait time and achieving rapid procedural readiness.

## Related Novel Delivery Systems
* **Synera (S-Caine) Patch:** Similar to the local heat application used in iontophoresis, the Synera patch utilizes a mixture of lidocaine and tetracaine integrated with a built-in *heating element*. This creates an exothermic reaction that significantly accelerates the onset of skin analgesia.

## Comparison: Active Transport vs. Passive Diffusion

| Feature | Iontophoresis / Heated Delivery | Traditional Topical (e.g., EMLA Cream) |
| :--- | :--- | :--- |
| **Delivery Mechanism** | Active transport <br> * Uses low electrical current or local heat | Passive diffusion <br> * Relies on melting point (eutectic mixture) |
| **Primary Clinical Benefit** | Markedly quickens the onset of action | Painless application but requires planning |
| **Onset of Action** | Rapid | Very slow (takes 30 to 60 minutes) |
| **Application Requirement** | Specialized equipment/patch generating current or heat | Thick layer under an occlusive dressing |

## Easy to Remember Mnemonic
To easily recall the core concept of Iontophoresis for exams, just remember that we are giving the local anesthetic a **CHARGE**:

* **C** - **Current** (A low electrical current is applied to the skin)
* **H** - **Heat** (Local heat can alternatively be used to drive the drug)
* **A** - **Accelerates** onset (The primary goal of the technique)
* **R** - **Rapid** tissue penetration across the stubborn keratinized layer
* **G** - **Gets** rid of the long wait times seen with passive diffusion
* **E** - **EMLA** alternative (Perfect for when you don't have 60 minutes to wait)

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
