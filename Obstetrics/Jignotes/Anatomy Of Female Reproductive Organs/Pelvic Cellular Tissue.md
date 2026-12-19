---
status: pending
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 5
Date: 2026-10-26
Time: 21:10
video link:
---
# Pelvic Cellular Tissue
#### Location and Boundaries
*   It lies between the pelvic peritoneum and the [[pelvic floor]] (specifically the upper surface of the levator ani and obturator internus muscles).
*   It serves as filler tissue that occupies all the available empty spaces between the pelvic viscera and the pelvic walls.
*   The loose pelvic cellular tissue is continuous with the tissue of the perinephric space and extends along the sheaths of [[blood vessels]] and other structures that enter and exit the peritoneal cavity.
#### Composition
The pelvic cellular tissue is made up of a combination of:
*   Fatty tissues
*   Connective tissues
*   Unstriated muscle fibers
#### Specializations and Condensations
*   **[[Pelvic Fascia#Parametrium|Parametrium]]**: This term describes the specific distribution of the pelvic cellular tissue located around the vaginal vault, the supravaginal part of the cervix, and extending into the layers of the broad ligament.^[![Parametrium](https://cdn1.imaios.com/i/imaios-images/web/images/eanatomy/modules/pelvis/images/v1/869919b4470f8c74a7e1ad664c5a09e7b12427761ae7d45bbaf9426e50c8e89e?ar=640:670&bg=000000&fit=crop&p=MzA2LDIyNA&t=UGFyYW1ldHJpdW0&tx=306&ty=224&w=350&wk=1&s=c180be4cfef5e6edd54f03b1c29e60e8)]
*   **Uterine Ligaments**: Thickened condensations of the pelvic cellular tissue occur, especially near the cervico-vaginal junction, to form fibrous ligaments that extend from the pelvic viscera to the pelvic walls on either side. These form the essential supports of the uterus to keep it in position. They include:
    *   **Mackenrodt’s ligaments** (also known as cardinal ligaments or transverse cervical ligaments)
    *   **Uterosacral ligaments**
    *   **Vesicocervical ligaments** (also called vesicocervical fascia)
#### Anatomical and Clinical Importance
1.  **Support of Pelvic Organs**: It provides foundational support to keep the pelvic organs, particularly the [[uterus]], in their proper anatomical position.
2.  **Protective Sheath**: It acts as a protective fascial covering or sheath for the [[pelvic blood vessels]], pelvic nerves, and the terminal part of the pelvic ureter.
3.  **Adaptation in Pregnancy**: The pelvic cellular tissue undergoes marked hypertrophy during pregnancy to widen up the pelvic spaces to accommodate the growing gravid uterus.
4.  **Spread of Pelvic Infection**: Because the pelvic cellular tissue fills all continuous pelvic spaces and wraps along neurovascular bundles, fluid, pus, or [[Hospital Infection Control|infection]] collected in this tissue can easily track and spread outside the pelvis. Common routes of infectious spread include:
    *   To the **perinephric region** tracking along the [[ureter]].
    *   To the **buttock** tracking along the gluteal vessels.
    *   To the **thigh** tracking along the external iliac vessels.
    *   To the **groin** tracking along the round ligament.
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
