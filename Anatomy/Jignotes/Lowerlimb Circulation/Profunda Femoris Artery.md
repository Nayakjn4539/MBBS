---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 835
---

# Profunda Femoris Artery

### Profunda Femoris Artery (Deep Artery of the Thigh)

The Profunda femoris artery is the largest and most significant branch of the [[Femoral artery]]. It acts as the principal arterial supply to all three muscle compartments of the thigh, as well as the muscles attached to the trochanters.

#### Origin and Course
*   **Origin:** It typically arises from the posterolateral aspect of the femoral artery, approximately 3.5 cm to 6.5 cm distal to the inguinal ligament (often near or just superior to the groin crease).
*   **Initial Course:** Initially lateral to the femoral artery, it rapidly spirals posterior to both the femoral artery and femoral vein to reach the medial side of the femur. 
*   **Descent:** It passes between the pectineus and adductor longus muscles, subsequently descending between the adductor longus and adductor brevis, and eventually continuing between the adductor longus and the [[Adductor magnus]].
*   **Termination:** The artery ultimately pierces the adductor magnus muscle and anastomoses with the upper muscular branches of the popliteal artery, ending its course as the **fourth perforating artery**.

#### Anatomical Relations
The intricate relations of the profunda femoris artery dictate its safe surgical access and vulnerability in traumatic injuries:
*   **Anteriorly:** Separated from the femoral artery by the femoral and deep femoral veins, and further distally by the adductor longus muscle.
*   **Posteriorly:** In proximodistal order, it lies over the iliacus, pectineus, adductor brevis, and adductor magnus muscles.
*   **Laterally:** The vastus medialis muscle separates the proximal portion of the artery from the femur.

> [!warning] Diagram Alert
> course and branches of the profunda femoris artery highlighting the perforating branches and circumflex arteries

#### Branches and Distribution
The profunda femoris artery gives off several vital branches that vascularize the hip and thigh:

| Branch Name | Origin & Course | Area of Distribution |
| :--- | :--- | :--- |
| **Lateral circumflex femoral artery** | May arise from the profunda femoris or directly from the femoral artery. Divides into ascending, transverse, and descending branches. | Supplies muscles of the anterior thigh. Participates in the Cruciate anastomosis and trochanteric anastomoses. |
| **Medial circumflex femoral artery** | Arises from the posteromedial aspect. Curves medially round the femur dividing into transverse and ascending branches. | Supplies adductor muscles. Crucial blood supply to the head and neck of the femur via retinacular vessels. |
| **Perforating arteries (1st, 2nd, 3rd)** | Arise sequentially: 1st above pectineus, 2nd at its lower border, 3rd on adductor longus. | Supply posterior thigh muscles. The **2nd perforating artery** typically gives off the nutrient artery to the femur. |
| **Terminal (4th) Perforating artery** | The terminal continuation of the profunda femoris artery through the adductor magnus. | Anastomoses with superior muscular branches of the popliteal artery. |
| **Muscular branches** | Numerous branches arising directly from the main trunk. | Supply the adductors and flexors (hamstrings). |

#### Clinical Significance
*   **Collateral Circulation:** The profunda femoris artery provides critical anastomotic channels (e.g., cruciate and trochanteric anastomoses). If the femoral artery is occluded proximal to the origin of the profunda femoris, these anastomotic networks maintain the blood supply to the lower limb, bypassing the blockage.
*   **Fractures & Ischemia:** The medial circumflex femoral branch gives off retinacular vessels that ascend along the femoral neck to supply the head of the femur. Intracapsular fractures of the femoral neck can damage these vessels, leading to avascular necrosis of the femoral head.

#### Surface Marking
To mark the profunda femoris artery on the surface:
1.  First, map the femoral artery (from the midinguinal point down to the adductor tubercle).
2.  The profunda artery is marked by joining two specific points on this femoral artery line:
    *   *Point 1:* 3.5 cm vertically below the midinguinal point.
    *   *Point 2:* 10 cm vertically below the midinguinal point.
3.  The artery is drawn slightly convex laterally in its upper part.

*Mnemonic for the branches of the Profunda Femoris Artery:*
**M**edical **L**earners **P**refer **M**nemonics!
*   **M**edical circumflex femoral artery
*   **L**ateral circumflex femoral artery
*   **P**erforating arteries (1st to 4th)
*   **M**uscular branches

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
