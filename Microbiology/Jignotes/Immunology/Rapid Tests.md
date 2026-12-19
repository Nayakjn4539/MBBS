---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 362
---

# Rapid Tests

### Rapid Tests in Immunology

Rapid tests have revolutionized the diagnosis of infectious diseases in modern clinical settings. They are highly valued for their simplicity, speed, and ability to be interpreted visually without the need for complex laboratory equipment. 

**Key Characteristics:**
*   **Speed:** Results are typically available within **10 to 30 minutes**.
*   **Simplicity:** Often designed as a simple "one-step method."
*   **User-friendly:** Require minimal training to perform and interpret.
*   **Visual Interpretation:** Rely on visually detectable markers that produce a color band or dot visible to the naked eye.
*   **Instrument-independent:** Do not require a spectrophotometer or luminometer.

There are two major formats of rapid immunoassays utilized in microbiology and immunology:
1.  **Immunochromatographic test** (also known as Lateral flow assay)
2.  **Flow-through assay**

---

#### 1. Immunochromatographic Test (ICT) / Lateral Flow Assay

The Immunochromatographic test is a strip-based assay where the sample moves horizontally across a membrane via capillary action. It is heavily utilized for detecting both a specific [[antigen]] and specific [[Antibody]] in clinical specimens.

**Structural Components of the Strip:**
*   **Sample pad**: The zone where the biological specimen is initially applied.
*   **Conjugate pad**: Contains the detector Antibody or antigen conjugated to a visually detectable marker. Common markers include:
    *   Colloidal gold
    *   Colloidal silver
    *   Latex beads
    *   Dye
*   **Nitrocellulose membrane**: The core matrix where the reaction occurs, containing two distinct lines:
    *   **Capture line (Test line):** Immobilized with specific antigens or antibodies to capture the target analyte.
    *   **Control line:** Immobilized with secondary antibodies to capture the excess unbound conjugate, proving the test fluid flowed correctly.
*   **Absorbent pad**: Located at the end of the strip to wick excess fluid and maintain capillary flow.

> [!warning] Diagram Alert
> Cross-section of an Immunochromatographic (ICT) strip showing the sequential arrangement of the Sample pad, Conjugate pad, Nitrocellulose membrane with Test and Control lines, and the terminal Absorbent pad.

**Mnemonic to remember the sequence of pads in a Lateral Flow Assay:**
**S**uper **C**ool **N**injas **A**ttack!
*   **S** = Sample pad
*   **C** = Conjugate pad
*   **N** = Nitrocellulose membrane (Test & Control lines)
*   **A** = Absorbent pad

**Mechanism of Action:**
1.  The specimen is applied to the sample pad and flows laterally by capillary action.
2.  If the target analyte is present, it binds to the labeled conjugate in the conjugate pad, forming an **antigen-antibody complex**.
3.  This complex continues to migrate laterally along the nitrocellulose membrane.
4.  At the capture line, the complex is bound by the immobilized capture molecules, concentrating the visible marker to form a distinct colored band.
5.  Free, unbound conjugate continues to flow and is captured at the control line, forming a second colored band. 

**Result Interpretation:**
*   **Positive:** Both the Test line and Control line appear.
*   **Negative:** Only the Control line appears.
*   **Invalid:** The Control line fails to appear (regardless of the Test line status). The test must be repeated.

**Clinical Examples:**
*   HBsAg detection (Hepatitis B surface antigen) using a cassette or strip format.
*   Malaria rapid diagnostic tests detecting Histidine rich protein-2 (Pf-HRP 2) or Parasite lactate dehydrogenase (pLDH).
*   Triage parasite panel (for detecting amoebiasis, giardiasis, and cryptosporidiosis).

---

#### 2. Flow-Through Assay

The Flow-through assay is an alternative rapid testing format where the fluid passes vertically through a porous membrane rather than horizontally. 

**Key Features & Mechanism:**
*   It utilizes a nitrocellulose membrane situated on top of a thick absorbent pad.
*   Target capture molecules (e.g., immobilized viral antigen) are spotted onto the membrane.
*   When the patient's sample is dropped onto the membrane, it filters vertically through it. The absorbent pad below draws the fluid downward.
*   If target antibodies are present in the sample, they bind to the immobilized antigens.
*   A detector reagent is then added. Frequently, a **Protein A conjugate** is used. Protein A has a high affinity for the Fc portion of [[IgG]] (IgG).
*   The binding of the Protein A conjugate results in visually detectable colored dots.

> [!warning] Diagram Alert
> Flow-through assay cassette demonstrating vertical fluid movement, showing test dots (e.g., HIV-1 and HIV-2) and a control dot immobilized on a porous membrane over an absorbent pad.

**Clinical Example: HIV TRI-DOT assay**
*   Used to differentiate between HIV-1 antibodies and HIV-2 antibodies.
*   **Test dots:** Specific immobilized HIV antigens capture corresponding antibodies from the serum. The Protein A conjugate binds to these captured antibodies, producing distinct pinkish-purple dots separately for HIV-1 and HIV-2.
*   **Control dot:** Captures any IgG present in the serum, forming a pinkish-purple dot to validate that the human serum was added and the reagents are functioning.

---

### Summary Comparison of Rapid Test Formats

| Feature | Immunochromatographic test | Flow-through assay |
| :--- | :--- | :--- |
| **Direction of Flow** | Horizontal (Lateral flow) | Vertical (Flow-through) |
| **Driving Force** | Capillary action | Gravity & underlying absorbent pad |
| **Visible Detection Format** | Color bands/lines | Color dots |
| **Common Markers Used** | Colloidal gold, Colloidal silver, Latex beads | Protein A conjugate |
| **Typical Clinical Application** | HBsAg detection, Malaria rapid diagnostic tests | HIV TRI-DOT assay |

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
