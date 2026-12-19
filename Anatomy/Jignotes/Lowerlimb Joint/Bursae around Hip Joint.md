---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 923
---
### Bursae Around the [[Hip Joint]]

Bursae are fluid-filled synovial sacs located at areas of potential friction around joints. Around the hip, they primarily cushion the tendons of large muscles gliding over bony prominences. 

#### Anterior Bursae
*   **Subtendinous Iliopectineal Bursa (Psoas Bursa):**
    *   **Location:** Lies deep to the tendon of the [[psoas major]] (iliopsoas muscle) and anterior to the hip joint capsule.
    *   **Communication:** It frequently communicates with the synovial cavity of the hip joint through a circular aperture in the anterior capsule. This opening is specifically located between the pubofemoral ligament and the descending (vertical) band of the iliofemoral ligament.

#### Lateral (Trochanteric) Bursae
These more distant bursae are associated with the distal attachments of the gluteal muscles at the greater trochanter of the femur.
*   **Trochanteric Bursa of [[Gluteus Maximus]] (Subgluteus Maximus Bursa):** Separates the deep surface of the gluteus maximus muscle from the greater trochanter and the proximal tendon of the vastus lateralis.
*   **Trochanteric Bursa of Gluteus Medius:** Situated between the tendon of the gluteus medius and the lateral surface of the greater trochanter.
*   **Trochanteric Bursa of Gluteus Minimus:** Located between the tendon of the gluteus minimus and the anterior aspect of the greater trochanter.

#### Posterior Bursae
*   **Ischial Bursa:**
    *   **Location:** Situated over the ischial tuberosity, cushioning the bone from the overlying gluteus maximus during sitting.

#### Clinical Anatomy
*   **Weaver's Bottom (Ischial Bursitis):** Inflammation of the ischial bursa. It is commonly seen in persons sitting for a long period of time on hard surfaces, leading to friction and swelling over the ischial tuberosity.
*   **Trochanteric Bursitis:** Inflammation of the bursae around the greater trochanter, commonly presenting as lateral hip pain that worsens with direct pressure or movement.
*   **Psoas Bursitis and Joint Effusion:** Because the iliopectineal bursa often communicates directly with the hip joint, pathological joint effusions or infections can readily spread into this bursa, presenting as deep anterior groin pain.

> [!warning] Diagram Alert
> anatomical locations of the bursae around the hip joint including anterior lateral and posterior views

### Mnemonic
To remember the major bursa groups around the hip, use **PIG**:
*   **P** - **P**soas bursa (anterior)
*   **I** - **I**schial bursa (posterior)
*   **G** - **G**luteal / Trochanteric bursae (lateral)

---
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
