---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 841
---

### Arterial Anastomosis on the Back of the Thigh

On the posterior aspect of the thigh, an important and continuous longitudinal chain of arterial anastomoses extends from the gluteal region down to the popliteal fossa. This network provides a crucial alternative route for blood supply to the lower limb, effectively bypassing the external iliac and femoral arteries if they become occluded.

> [!warning] Diagram Alert
> Flowchart showing the longitudinal arterial anastomoses on the back of the thigh from the gluteal region down to the popliteal artery

#### Sequential Chain of Anastomoses
The longitudinal chain is formed, in a proximodistal (top-to-bottom) order, by the following key anastomotic connections:

1. **Trochanteric Anastomosis**
2. **Cruciate Anastomosis**
3. **Anastomoses between the Perforating Arteries**
4. **Anastomosis around the Sciatic Nerve**
5. **Anastomosis with the [[Popliteal artery]]**

---

#### 1. Trochanteric Anastomosis
*   **Location:** Situated near the trochanteric fossa of the femur.
*   **Arteries Involved:**
    *   *Ascending branch* of the Medial circumflex femoral artery.
    *   *Descending branch* of the superior gluteal artery.
    *   *Descending branch* of the [[Inferior gluteal artery]].
    *   *Note:* The lateral circumflex femoral artery and the first perforating artery may also contribute, creating an extracapsular arterial ring around the femoral neck.
*   **Function:** It gives rise to retinacular vessels that pierce the joint capsule and ascend along the femoral neck to provide the primary blood supply to the head of the femur.

#### 2. Cruciate Anastomosis
*   **Location:** Situated over the upper part of the back of the femur, exactly at the level of the middle of the lesser trochanter.
*   **Arteries Involved:** Forms a cross-like (cruciate) pattern connecting four major arteries:
    *   *Transverse branch* of the medial circumflex femoral artery.
    *   *Transverse branch* of the lateral circumflex femoral artery.
    *   *Descending branch* of the inferior gluteal artery.
    *   *Ascending branch* of the first perforating artery (from the profunda femoris).

**Mnemonic for the arteries of the Cruciate Anastomosis:** **M**y **L**eg **I**s **F**ine
*   **M**edial circumflex femoral (*transverse branch*)
*   **L**ateral circumflex femoral (*transverse branch*)
*   **I**nferior gluteal (*descending branch*)
*   **F**irst perforating (*ascending branch*)

#### 3. Anastomoses of the Perforating Arteries
*   The perforating arteries (branches of the profunda femoris) form a chain of anastomoses with one another down the posterior compartment of the thigh.
*   The **first perforating artery** connects superiorly with the cruciate anastomosis.
*   The subsequent perforating arteries (second and third) link sequentially with each other down the linea aspera.

#### 4. Anastomosis around the Sciatic Nerve
*   A distinct, delicate longitudinal anastomosis is formed directly on the [[Sciatic nerve]].
*   It consists of the *companion artery of the sciatic nerve* (a branch of the inferior gluteal artery) anastomosing distally with branches from the various perforating arteries.

#### 5. Popliteal Anastomosis
*   **Location:** Lower part of the posterior thigh, approaching the popliteal fossa.
*   **Arteries Involved:** The **fourth perforating artery** anastomoses directly with the superior muscular branches of the popliteal artery, completing the longitudinal chain.

---

#### Summary of the Anastomotic Chain

| Anastomosis | Location | Primary Arterial Contributions |
| :--- | :--- | :--- |
| **Trochanteric** | Near trochanteric fossa | Superior & inferior gluteal (*descending*), medial circumflex femoral (*ascending*) |
| **Cruciate** | Level of lesser trochanter | Inferior gluteal (*descending*), 1st perforating (*ascending*), medial & lateral circumflex (*transverse*) |
| **Perforating** | Back of thigh | 1st, 2nd, 3rd, and 4th perforating arteries linking sequentially |
| **Popliteal** | Above popliteal fossa | 4th perforating artery and superior muscular branches of popliteal artery |

---

#### Clinical Significance
*   **Collateral Circulation:** This extensive, uninterrupted chain of anastomoses establishes a crucial vital bypass for the lower limb.
*   **Femoral Artery Occlusion:** If the femoral artery or external iliac artery is ligated, injured, or gradually occluded proximally, blood from the internal iliac system (via the gluteal arteries and obturator artery) bypasses the blockage. Blood flows down the back of the thigh through this anastomotic chain to reach the popliteal artery, preventing ischemia and ensuring the survival of the leg and foot.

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
