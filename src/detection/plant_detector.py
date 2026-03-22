import cv2


def detect_plants(mask, original_image, rows):

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    vegetation_count = 0

    for contour in contours:

        area = cv2.contourArea(contour)

        # remove tiny noise
        if area < 800:
            continue

        # remove very large vegetation blobs
        if area > 20000:
            continue

        x, y, w, h = cv2.boundingRect(contour)

        center_x = x + w // 2
        center_y = y + h // 2

        # Check distance from irrigation rows
        near_row = False

        for x1, y1, x2, y2 in rows:

            row_x = x1  # rows are vertical

            if abs(center_x - row_x) < 60:  # corridor width
                near_row = True
                break

        if not near_row:
            continue

        vegetation_count += 1

        cv2.rectangle(
            original_image,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    return original_image, vegetation_count
