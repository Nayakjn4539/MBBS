---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 241
---

# Telecobalt

# Telecobalt (External Beam Radiotherapy)

**Telecobalt therapy** (also known as teletherapy) is a foundational modality of **External Beam Radiotherapy (EBRT)** where the radiation source is located at a distance from the human body. The most commonly used radiation source for this modality is the artificial radioisotope **Cobalt-60**.

## Basics of Cobalt-60

*   **Origin:** Cobalt-60 is an artificial radioisotope. Its naturally occurring, non-radioactive form is **Cobalt-59**.
*   **Production:** It is produced in a nuclear reactor by bombarding stable Cobalt-59 with neutrons (neutron activation). 
*   **Half-Life:** It has a relatively long half-life of approximately **5.26 to 5.3 years**.
*   **Radiation Emission:** Cobalt-60 decays by emitting beta particles and high-intensity **gamma rays** ($\gamma$-rays), which are the actual therapeutic components used to destroy cancer cells.

## Clinical Applications of Telecobalt

Telecobalt machines utilize the penetrating power of gamma rays to treat various malignancies:
*   **Deep-Seated Tumors:** Historically utilized for slightly deep to deep tumors. Specifically, Cobalt-60 gamma rays are often used for tumors of the head and neck region, which are typically located at a depth of 7 to 8 cm.
*   **Stereotactic Radiosurgery (Gamma Knife):** A highly specialized application of Cobalt-60 is the **Gamma Knife**. 
    *   *Mechanism:* It consists of multiple Cobalt-60 radioactive sources housed within a specialized helmet. 
    *   *Function:* These sources focus multiple high-intensity gamma beams precisely onto a single target point. 
    *   *Indications:* Used for intracranial lesions like solitary cerebral metastasis, acoustic schwannomas, pituitary adenomas, and arteriovenous malformations (AVMs).

## Telecobalt vs. Modern Alternatives (LINAC)

While Telecobalt was the gold standard for decades, it has largely been superseded by Linear Accelerators (LINACs). Understanding the drawbacks of Cobalt-60 helps explain this shift.

| Aspect | Telecobalt (Cobalt-60 Machine) | Linear Accelerator (LINAC) |
| :--- | :--- | :--- |
| **Radiation Source** | Uses a live, decaying radioactive isotope (Cobalt-60). | Modifies heavy-duty X-ray tubes; no radioactive elements used. |
| **Beam Modulation** | Emits a rigid beam. *Does not* allow for easy beam intensity modulation. | Allows easy modulation of beam intensity (e.g., IMRT). |
| **Radiation Safety** | Manual handling of the isotope exposes department staff to continuous radiation hazards. | Radiation only exists when the machine is turned on (safer for staff). |
| **Collateral Damage** | Normal tissue lying in the direct path of the rigid beam is exposed to higher doses of radiation. | Advanced conforming reduces normal tissue exposure. |
| **Maintenance** | Requires periodic source replacement due to natural half-life decay (~5.3 years). | No source decay; requires electronic and mechanical maintenance. |

## Quick Mnemonic to Remember Telecobalt

To easily recall the core concepts of Cobalt-60 in teletherapy, remember the acronym **C-O-B-A-L-T**:

*   **C** - **Constant** gamma emission (it is always "on" and decaying, unlike electrically generated X-rays).
*   **O** - **Outside** the body (Teletherapy is an external beam technique).
*   **B** - **Brain** targets treated specifically via the *Gamma Knife* (Stereotactic Radiosurgery).
*   **A** - **Artificial** isotope (synthesized from natural Co-59 in a nuclear reactor).
*   **L** - **Long** half-life (approximately 5.26 years).
*   **T** - **Toxicity** risk to staff (manual handling of the live radioactive source poses significant occupational exposure risks).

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
