---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 438
---

# Describe about chlorine demand and residual chlorine. involved

### **Chlorine Demand and Residual Chlorine**

**Chlorine Demand**
*   **Definition:** It is the exact difference between the *amount of chlorine added* to the water and the *amount of residual chlorine remaining* at the end of a specific contact period (usually 60 minutes) at a given temperature and pH.
*   **Significance:** It represents the total amount of chlorine required to destroy bacteria and completely oxidize all organic matter and ammoniacal substances present in the water. 
*   **Measurement:** The chlorine demand of water is practically estimated using **Horrock’s Apparatus**.

**Residual Chlorine**
*   **Definition:** The amount of free (and combined) chlorine that remains active in the water *after* the chlorine demand has been entirely met (beyond the "break-point").
*   **Importance:** A continuous maintenance of "free" residual chlorine provides a crucial **margin of safety** against subsequent microbial contamination that might occur during storage, distribution, or drawing of water.
*   **Recommended Levels:** A minimum concentration of **0.5 mg/L (ppm) of free residual chlorine** for a contact period of at least **1 hour** is absolutely essential to effectively kill bacteria and viruses.
*   **Testing:** It is measured using the **Orthotolidine (OT)** or **Orthotolidine-Arsenite (OTA)** tests. The OTA test is superior as it detects free and combined chlorine separately without interference from nitrites, iron, or manganese.

---

### **Steps Involved in Disinfection of a Well Through Chlorination**

The most effective and cheapest method of disinfecting wells, especially during waterborne epidemics, is the use of bleaching powder. 

> [!warning] Diagram Alert
> A sequential flowchart showing the 6 steps of well disinfection: 1. Calculate Volume -> 2. Estimate Amount -> 3. Dissolve in Bucket -> 4. Delivery into Well -> 5. 1-Hour Contact Time -> 6. OTA Testing

**1. Find the Volume of Water in the Well**
*   Measure the depth of the water column (*h*) in meters.
*   Measure the diameter of the well (*d*) in meters to find the radius (*r = d/2*).
*   **Formula:** $Volume (in litres) = 3.14 \times r^2 \times h \times 1000$ (Since 1 cubic meter = 1,000 litres of water).

**2. Find the Amount of Bleaching Powder Required**
*   Estimate the exact chlorine demand using **Horrock’s Apparatus**.
*   <u>*Rule of thumb:*</u> Roughly **2.5 grams** of good-quality bleaching powder (~33% available chlorine) is required to disinfect 1,000 litres of water, yielding an applied dose of about 0.7 mg/L.

**3. Dissolve the Bleaching Powder in Water**
*   Place the calculated amount of bleaching powder in a bucket (never put more than 100 grams per bucket) and make a thin paste with a little water.
*   Fill the bucket up to three-fourths with water, stir vigorously, and allow it to sediment for 5 to 10 minutes so the lime settles down.
*   Transfer the clear supernatant (which is the active chlorine solution) into another bucket.
*   <u>*Crucial Precaution:*</u> Discard the settled chalk/lime at the bottom. **Never** pour the sediment into the well, as it will uselessly increase the hardness of the water.

**4. Delivery of the Chlorine Solution into the Well**
*   Lower the bucket containing the supernatant chlorine solution below the well's water surface.
*   Agitate the water by moving the bucket violently in both vertical and lateral directions to ensure thorough and uniform mixing of the chlorine solution into the well.

**5. Allow a Contact Period**
*   Allow a strict contact period of **one hour** before permitting anyone to draw water from the well. 

**6. Perform the Orthotolidine Arsenite (OTA) Test**
*   At the end of the one-hour contact period, perform the OTA test to verify the level of free residual chlorine.
*   If the free residual chlorine is **< 0.5 mg/L**, the entire chlorination procedure must be repeated. 
*   <u>*Timing:*</u> Wells are best disinfected at night after the day’s draw-off is complete. During epidemics, they must be disinfected every day.

---

### **Mnemonic for Steps of Well Disinfection**

To easily remember the exact sequence of well disinfection, use this funny mnemonic:
**"Vampires Always Drink Dirty Cold O-blood!"**
*   **V**ampires = **V**olume calculation of the water
*   **A**lways = **A**mount of bleaching powder estimation (Horrock's)
*   **D**rink = **D**issolve bleaching powder in a bucket (discard lime)
*   **D**irty = **D**elivery of the solution into the well
*   **C**old = **C**ontact period of 1 hour
*   **O**-blood = **O**TA Test to confirm residual chlorine

---

### **Clinical & Public Health Relevance**
*   **Epidemic Containment:** Prompt chlorination of open dug wells and shallow wells is the frontline community defense during explosive outbreaks of faecal-oral infections like **Cholera (Vibrio cholerae)**, Enteric Fever (Typhoid), and Viral Hepatitis A/E.
*   **The Biological Shield:** Maintaining exactly 0.5 ppm of free residual chlorine prevents outbreaks by neutralizing pathogens introduced when villagers dip contaminated personal buckets or ropes into the sanitary well. 
*   **Limitations to Remember:** While chlorination is highly lethal to vegetative bacteria and viruses, public health officers must remember it has little to no effect on *bacterial spores*, *protozoal cysts* (like Giardia/Amoeba), *helminthic ova*, and *cyclops* (vector for Guinea worm) in normal doses.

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
