---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 243
---

# Linear Accelerator

# Linear Accelerator (LINAC) in Radiotherapy

## Core Concept and Mechanism
A Linear Accelerator (LINAC) is the currently preferred and most commonly used device for delivering **External Beam Radiotherapy (EBRT)**, also known as **Teletherapy**, to patients with cancer. 

*   **Basic Structure:** Functionally, a LINAC is a highly advanced, modified heavy-duty X-ray tube.
*   **Mechanism of Action:** It utilizes high-frequency electromagnetic waves to accelerate electrons from a source to extremely high speeds. These accelerated electrons are then directed to hit a heavy metal target (like tungsten), which results in a high-energy therapeutic output.
*   **Distance:** The radiation source is maintained at a specific distance from the patient's body, which is the defining characteristic of Teletherapy.

## Types of Radiation Beams Produced
A massive advantage of modern LINAC machines is their dual-output capability. The machine can generate two fundamentally different types of beams depending on the tumor's depth and clinical requirement:

1.  **Megavoltage X-rays (Photons):** 
    *   *How it's made:* Created when the accelerated electrons strike the internal metal target.
    *   *Clinical Use:* These are highly penetrating beams utilized to treat **deep-seated tumors** (e.g., prostate cancer, cervical cancer).
2.  **Electron Beams:** 
    *   *How it's made:* The metal target is moved out of the path, allowing the pure, accelerated electron beam to exit the machine directly.
    *   *Clinical Use:* Electrons have minimal penetrative power and deposit their energy rapidly near the surface. They are ideal for treating **superficial tumors** (e.g., skin cancers, lip tumors, or treating lymph nodes directly over the spinal cord).

## Advantages Over Cobalt-60 Machines
Historically, Cobalt-60 machines were the workhorses of teletherapy. LINACs have largely replaced them globally due to several critical advantages:

*   **No Radioactive Elements Used:** LINACs produce radiation artificially using electricity. Once the power is switched off, radiation production stops entirely. This eliminates the need for manual handling of radioactive isotopes and drastically reduces accidental radiation exposure hazards to the department staff.
*   **Easy Beam Intensity Modulation:** LINACs allow for the precise shaping and modulation of the radiation beam's intensity to match the exact 3D configuration of the tumor. This paves the way for high-precision treatments like Intensity-Modulated Radiotherapy (IMRT).

## Specialized Clinical Applications
Beyond standard fractionated external beam radiotherapy, LINACs are uniquely suited for high-precision targeted therapies:

*   **Stereotactic Radiosurgery (SRS):** LINACs can be specialized to deliver a massive, highly focused, single ablative dose of X-rays to a precise target in one session. It is an excellent non-invasive alternative to surgery for conditions such as:
    *   Solitary cerebral metastasis
    *   Arteriovenous malformations (AVMs)
    *   Small benign tumors like meningiomas and schwannomas (e.g., Acoustic neuroma)
    *   Pituitary adenomas

## Obsidian Study Table: LINAC vs. Cobalt-60

| Feature | Linear Accelerator (LINAC) | Cobalt-60 Machine |
| :--- | :--- | :--- |
| **Source of Radiation** | Artificial (Electrical acceleration of electrons) | Natural Radioactive Isotope (Cobalt-60) |
| **Radiation Output** | <ul><li>High-energy X-rays (Photons)</li><br><li>Electron beams</li></ul> | <ul><li>Continuous Gamma rays</li></ul> |
| **Beam Modulation** | Highly feasible (allows advanced techniques like IMRT) | Does not allow easy beam intensity modulation |
| **Safety & Handling** | Safer. Zero radiation when turned off. No radioactive core handling. | Constant radiation emission. Requires heavy shielding and risky manual handling of the source. |
| **Application Scope** | Deep and Superficial tumors | Mostly deeper tumors (limited by penetration capability) |

## Memory Aid / Mnemonic
To easily remember the key benefits of a **LINAC** over older radiotherapy modalities, remember that LINAC is **S.A.F.E.**:

*   **S** - **S**uperficial AND deep tumors can be treated (Electrons for superficial, X-rays for deep).
*   **A** - **A**rtificial source (No live, constantly decaying radioactive isotopes like Cobalt-60).
*   **F** - **F**ocused beam modulation (Easy modulation of beam intensity for precision targeting).
*   **E** - **E**xposure risk to staff is zero when the machine is switched off.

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
