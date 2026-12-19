---
status: pending
tags: []
subject: Radiology
topic: Pelvis
up: 130
---

# Normal Pelvis X-Ray

# Radiographic Anatomy of the Normal Pelvis

## The "Pretzel" Concept of the Pelvis
When evaluating a frontal radiograph of the pelvis, it is highly useful to visualize it as a **pretzel**. This is a fundamental concept in trauma radiology because, just like a hard baked pretzel, the pelvis is a rigid bony ring structure that rarely breaks in only one place. 

The pelvic "pretzel" consists of **three distinct rings**:
1. **The Central Pelvic Inlet:** The large, main central ring formed by the sacrum, the bilateral iliac bones, and the pubic bones. 
2. **Two Obturator Canals:** The two smaller, lower rings formed by the pubic rami superiorly and the ischial rami inferiorly. 

*Mnemonic for Pelvic Fractures:* **PRETZEL** 
**P**elvic **R**ings **E**asily **T**ear, **Z**ero in on **E**xtra **L**esions. (Because of the ring structure, if you find one fracture or displacement in the pelvic ring, you must actively search for a second fracture or ligamentous disruption).

## Bones and Articulations
The stability and anatomy of the pelvis rely on several key articulations and bony landmarks:
* **Sacroiliac (SI) Joints:** These are the strong, weight-bearing articulations between the central sacrum and the two iliac wings. 
* **Pubic Symphysis:** The midline cartilaginous joint where the two pubic bones fuse and articulate. The normal width of this space varies significantly by age. Widening is considered abnormal (indicating trauma or inflammation) if it exceeds **10 mm** in early childhood, **6 mm** in young adults, and **3 mm** in older adults. 
* **The Hip Joint (Acetabulum and Proximal Femur):** A classic ball-and-socket joint where the femoral head rests inside the pelvic acetabulum. The femoral neck connects the head to the greater and lesser trochanters. 
* **Hip Joint Capsule Boundary:** A helpful anatomical landmark is an imaginary line drawn from the top of the greater trochanter to the top of the lesser trochanter. The capsule of the hip joint extends down to exactly this precise line, which is critical for determining whether a femoral neck fracture is intracapsular or extracapsular. 

## Key Radiographic Lines of the Pelvis and Hip
Evaluating normal alignment requires tracing several invisible lines. Disruption of these lines indicates underlying pathology, from developmental dysplasia to subtle fractures or degenerative disease.

| Radiographic Line | Normal Anatomy & Explanation | Clinical Significance of Disruption |
|---|---|---|
| **Shenton's Line** | <ul><li>A continuous, smooth curve drawn along the inferior border of the superior pubic ramus and the medial border of the femoral neck.</li></ul> | <ul><li>Disruption indicates superior displacement of the femoral head.</li><br><li>Commonly lost in **Developmental Dysplasia of the Hip (DDH)**.</li></ul> |
| **Ilioischial Line** | <ul><li>A vertical line running down the posterior column of the pelvis.</li><br><li>The acetabular line should stay lateral to this line.</li></ul> | <ul><li>If the acetabular line projects medial to the ilioischial line by >3 mm (men) or >6 mm (women), it diagnoses **Protrusio Acetabuli**.</li><br><li>Common causes include Rheumatoid Arthritis, Paget's disease, and osteomalacia.</li></ul> |
| **Klein's Line** | <ul><li>A line drawn along the superior edge of the femoral neck.</li><br><li>It should normally intersect at least a small portion (1/5th to 1/4th) of the lateral femoral capital epiphysis.</li></ul> | <ul><li>If the line fails to intersect the epiphysis, it indicates a **Slipped Capital Femoral Epiphysis (SCFE)**.</li></ul> |
| **Hilgenreiner's Line** | <ul><li>A horizontal line drawn directly through the centers of both triradiate (Y) cartilages in the pediatric pelvis.</li></ul> | <ul><li>Serves as a baseline for measuring the acetabular angle and evaluating hip subluxation in infants.</li></ul> |
| **Perkin's Line** | <ul><li>A vertical line drawn downward from the lateral edge of the acetabular roof, perpendicular to Hilgenreiner's line.</li></ul> | <ul><li>The normal femoral head should sit in the lower inner quadrant formed by these intersecting lines; inferolateral displacement indicates DDH.</li></ul> |

## Technical Factors and Soft Tissue Anatomy
* **KUB (Kidneys, Ureters, Bladder) Radiograph:** The standard plain film covering the abdomen and pelvis. It is usually performed with the patient supine using a relatively low voltage technique (60-65 kV) to maximize soft-tissue contrast. A large 35 x 43 cm cassette is positioned with its lower border at the symphysis pubis to ensure the entire pelvic cavity and urethra are included.
* **Psoas Shadows:** The lateral margins of the psoas muscles are typically visible due to surrounding retroperitoneal fat planes. However, it is a normal variant for the right psoas outline to be blurred in approximately 19% of healthy individuals. 
* **Bladder Outline:** The urinary bladder can often be visualized in the true pelvis as a soft tissue density surrounded by pelvic fat planes. In females, a vaginal tampon may occasionally be seen on imaging as a distinct structure which can displace the bladder base.
* **Bowel Gas:** Gas is normally present in the colon and rectum within the pelvic cavity, providing natural contrast but occasionally obscuring bony details. 

## Normal Variations and Common Pitfalls
* **Osteitis Condensans Ilii:** Bilateral, symmetric triangular areas of sclerosis on the iliac side of the sacroiliac joints. This is a normal, benign variant, most frequently seen in parous women, and importantly, the actual SI joint space remains completely preserved (unlike in Ankylosing Spondylitis).
* **Children vs. Adults:** In pediatric pelvis X-rays, the triradiate cartilage (where the ilium, ischium, and pubis meet in the acetabulum) is open and unossified, and a notch above the acetabulum may be present. These are normal developmental features and should not be mistaken for a fracture.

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
