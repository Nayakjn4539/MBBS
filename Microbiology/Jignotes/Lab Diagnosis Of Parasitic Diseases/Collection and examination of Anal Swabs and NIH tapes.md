---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 266
---

# Collection and examination of Anal Swabs and NIH tapes

### Indications for Perianal Specimen Collection
*   Perianal swabs and tapes are utilized primarily when parasite eggs are deposited on the surface of the perianal skin rather than being shed directly into the feces.
*   Standard [[Viral Gastroenteritis#Stool Examination|stool examination]] is rarely effective for these specific pathogens, making these specialized collection techniques the gold standard for diagnosis.

### Target Organisms
The following parasites are classically detected using these methods:
*   ***[[Enterobius vermicularis]]*** (commonly known as the pinworm) – The most common indication.
*   ***[[Schistosoma mansoni]]*** 
*   ***Taenia species*** 

### Timing of Collection
*   Specimens must be collected strictly in the **early morning**.
*   Collection must occur **before** the patient takes a bath, washes the [[perineum]], or defecates, as female worms migrate to the perianal region at night to lay their eggs.

### Specimen Collection Methods

#### 1. Cellophane Tape Method
*   A piece of clear cellulose acetate tape is applied firmly against the unwashed perianal region.
*   The adhesive side of the tape picks up the parasitic eggs deposited on the skin folds.
*   The tape is then carefully removed and applied adhesive-side down onto a clear glass slide.
*   The prepared slide is directly observed under a light microscope for the detection of eggs.

#### 2. NIH Swab Method
This is a standardized modification of the tape method, originally devised by the National Institute of Health (USA).
*   **Components**: It consists of a glass rod with a piece of cellophane tape attached to its tip by a rubber band. The opposite end of the glass rod is fixed to a rubber stopper and housed safely inside a test tube for transport.
*   **Procedure**:
    1. Remove the glass rod from the test tube.
    2. Roll the cellophane part of the rod firmly over the perineal skin and perianal skin area to collect the microscopic sample.
    3. Detach and transfer the tape to a microscope slide.
    4. Perform direct microscopic examination.

> [!warning] Diagram Alert
> Illustration of the NIH swab components including the test tube, rubber stopper, and glass rod with cellophane tape, alongside a flowchart demonstrating the application of the tape to the perianal folds

### Microscopic Findings
When examining the slides prepared from these methods, the laboratory evaluates the morphological characteristics of the recovered ova:
*   **Enterobius vermicularis eggs**:
    *   **Shape**: Characteristic planoconvex eggs (flattened along one side and convex on the other, resembling a "D" shape).
    *   **Size**: Typically measure **50–60 µm × 20–30 µm**.
    *   **Contents**: Frequently contain a developing [[Hymenolepis Nana#Larva|larva]] inside the egg shell.

**Mnemonic to remember Pinworm Egg Characteristics:**
Think of the word **P-I-N**:
*   **P** – Planoconvex shape
*   **I** – Infectious larva inside
*   **N** – NIH swab used for detection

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
