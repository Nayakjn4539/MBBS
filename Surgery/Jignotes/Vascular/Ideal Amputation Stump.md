---
status: pending
tags: []
subject: Surgery
topic: Vascular
up: 252.1
Date: 2026-06-13
Time: 17:33
video link:
---
### **The Ideal Amputation Stump**

An amputation stump must be properly constructed to ensure optimal function, painless weight-bearing, and seamless prosthetic fitting.

>[!Warning] Diagram alert: 
>Line drawing showing the ideal conical shape of a below-knee amputation stump, highlighting the anteriorly placed scar, beveled tibia, shorter fibula, and posterior muscle padding.

#### **Clinical Characteristics of an Ideal Stump**

- **Healing:** Should heal adequately by _primary intention_ (1st intention).
- **Shape & Contour:** Must possess a rounded, gentle contour with adequate muscle padding, tapering into a **conical shape**.
- **Skin:** Should not be infolded, and there must be absolutely _no redundant soft tissue_.
- **Scar Quality and Placement:** The scar should be thin and placed in a location where it is **not exposed to pressure** during prosthetic use. It should not interfere with prosthetic function.
- **Mobility:** The skin and the scar must be freely mobile over the underlying tissues and bone. This is achieved by closing the deep fascia properly. When the skin is mobile, the socket of the prosthesis uses it like a piston to move seamlessly like a joint.
- **Vascularity & Mobility:** Must have an adequate blood supply and full, supple range of movement in the adjacent proximal joints.
- **Sensation:** The stump must be completely free from tenderness.

#### **Conical Bearing Requirements**

To achieve an ideal conical-bearing stump, the surgeon must ensure the following technical outcomes:

1. **No Projecting Bone:** The bone must be smoothly cut and beveled so it does not project into or press against the skin flap.
2. **Myoplastic Closure:** Muscles should be correctly sutured over the bone end to provide a dynamic and well-padded cushion.
3. **Absence of Neuromas:** Nerves must be pulled down, divided sharply, and allowed to retract deep into soft tissues to prevent the formation of a painful stump neuroma.

#### **Ideal Stump Lengths**

Maintaining sufficient length is critical for the leverage required to bear a prosthesis effectively.

|Amputation Level|Ideal Stump Length|
|:--|:--|
|**Below-Knee (B-K)**|7.5 cm (minimum) to 12.5 cm from the tibial tuberosity|
|**Above-Knee (A-K)**|23 cm from the greater trochanter|
|**Above & Below Elbow**|20 cm stump length|

#### **Specific Site Considerations: Below-Knee (B-K) Amputation**
The below-knee amputation is the most common and functionally successful major lower limb amputation because it preserves the knee joint. To achieve an ideal stump here:

- A **long posterior flap** is utilised so that the final scar is placed safely over the anterior aspect, away from weight-bearing friction.
- The **fibula** must be divided higher than the proposed cut site of the tibia; otherwise, its sharp end will cause pressure necrosis on the skin flap.
- The **tibial stump** must be beveled anteriorly to ensure a smooth, rounded bony contour.

---

**Mnemonic: The "6 S's" of an Ideal Stump** To quickly recall the features of a perfect amputation stump for exams:

- **S**hape: _Conical_ and rounded contour.
- **S**kin: _Smooth_, not infolded, no redundant tissue.
- **S**car: _Supple_, thin, freely mobile, and away from pressure points.
- **S**ize: _Sufficient_ length for prosthetic leverage.
- **S**upply: _Strong_ vascularity (adequate blood supply).
- **S**ensation: _Sensory-intact_ but absolutely non-tender (no neuromas).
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
