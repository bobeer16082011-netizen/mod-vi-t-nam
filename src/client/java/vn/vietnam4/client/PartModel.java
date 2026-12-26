package vn.vietnam4.client;

import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.mojang.blaze3d.vertex.PoseStack;

import net.minecraft.client.renderer.SubmitNodeCollector;
import net.minecraft.client.renderer.rendertype.RenderTypes;
import net.minecraft.client.renderer.texture.OverlayTexture;

import vn.vietnam4.VietNam;

/**
 * Đọc một tệp mô hình khối của mod rồi vẽ nó trong BlockEntityRenderer, để xoay được cả cụm (vải võng, thân
 * đèn, đuôi giấy). Chỉ cần những gì các mô hình này dùng: hộp, xoay một trục, ảnh theo từng mặt.
 */
final class PartModel {
    private static final Map<String, PartModel> CACHE = new HashMap<>();
    private static final String[] FACES = {"down", "up", "north", "south", "west", "east"};
    /** 4 góc của từng mặt (0 = from, 1 = to), thứ tự như trò chơi dùng. */
    private static final int[][][] CORNERS = {
            {{0, 0, 1}, {0, 0, 0}, {1, 0, 0}, {1, 0, 1}},
            {{0, 1, 0}, {0, 1, 1}, {1, 1, 1}, {1, 1, 0}},
            {{1, 1, 0}, {1, 0, 0}, {0, 0, 0}, {0, 1, 0}},
            {{0, 1, 1}, {0, 0, 1}, {1, 0, 1}, {1, 1, 1}},
            {{0, 1, 0}, {0, 0, 0}, {0, 0, 1}, {0, 1, 1}},
            {{1, 1, 1}, {1, 0, 1}, {1, 0, 0}, {1, 1, 0}}};
    private static final float[][] NORMALS = {{0, -1, 0}, {0, 1, 0}, {0, 0, -1}, {0, 0, 1}, {-1, 0, 0}, {1, 0, 0}};

    /** v = 4 đỉnh, mỗi đỉnh x, y, z (px) rồi u, v (0..1). */
    private record Quad(float[] v, float nx, float ny, float nz) {}

    private final Map<String, List<Quad>> byTexture = new LinkedHashMap<>();

    static PartModel get(String name) {
        return CACHE.computeIfAbsent(name, PartModel::load);
    }

    private static PartModel load(String name) {
        PartModel model = new PartModel();
        String path = "/assets/vn4/models/block/" + name + ".json";
        try (InputStream in = PartModel.class.getResourceAsStream(path)) {
            if (in == null) {
                VietNam.LOGGER.warn("Thieu mo hinh dung dua {}", path);
                return model;
            }
            try (Reader reader = new InputStreamReader(in, StandardCharsets.UTF_8)) {
                model.read(JsonParser.parseReader(reader).getAsJsonObject());
            }
        } catch (Exception ex) {
            VietNam.LOGGER.warn("Khong doc duoc mo hinh {}", path, ex);
        }
        return model;
    }

    private void read(JsonObject json) {
        JsonObject textures = json.getAsJsonObject("textures");
        for (var item : json.getAsJsonArray("elements")) {
            JsonObject e = item.getAsJsonObject();
            float[][] box = {floats(e.getAsJsonArray("from")), floats(e.getAsJsonArray("to"))};
            JsonObject rot = e.getAsJsonObject("rotation");
            JsonObject faces = e.getAsJsonObject("faces");
            for (int f = 0; f < 6; f++) {
                JsonObject face = faces.getAsJsonObject(FACES[f]);
                if (face == null) {
                    continue;
                }
                float[] uv = floats(face.getAsJsonArray("uv"));
                int turn = face.has("rotation") ? face.get("rotation").getAsInt() / 90 : 0;
                float[] v = new float[20];
                for (int i = 0; i < 4; i++) {
                    float[] p = {box[CORNERS[f][i][0]][0], box[CORNERS[f][i][1]][1], box[CORNERS[f][i][2]][2]};
                    if (rot != null) {
                        rotate(p, floats(rot.getAsJsonArray("origin")), rot.get("axis").getAsString(),
                                rot.get("angle").getAsFloat());
                    }
                    int k = (i + turn) % 4;
                    System.arraycopy(p, 0, v, i * 5, 3);
                    v[i * 5 + 3] = (k == 0 || k == 1 ? uv[0] : uv[2]) / 16.0f;
                    v[i * 5 + 4] = (k == 0 || k == 3 ? uv[1] : uv[3]) / 16.0f;
                }
                float[] n = NORMALS[f].clone();
                if (rot != null) {
                    rotate(n, new float[3], rot.get("axis").getAsString(), rot.get("angle").getAsFloat());
                }
                String key = face.get("texture").getAsString().substring(1);
                String texture = textures.get(key).getAsString();
                texture = texture.substring(texture.indexOf(':') + 1);
                byTexture.computeIfAbsent("textures/" + texture + ".png", t -> new ArrayList<>())
                        .add(new Quad(v, n[0], n[1], n[2]));
            }
        }
    }

    private static float[] floats(JsonArray a) {
        float[] out = new float[a.size()];
        for (int i = 0; i < out.length; i++) {
            out[i] = a.get(i).getAsFloat();
        }
        return out;
    }

    private static void rotate(float[] p, float[] origin, String axis, float degrees) {
        float c = (float) Math.cos(Math.toRadians(degrees));
        float s = (float) Math.sin(Math.toRadians(degrees));
        float x = p[0] - origin[0];
        float y = p[1] - origin[1];
        float z = p[2] - origin[2];
        switch (axis) {
            case "x" -> {
                float ny = y * c - z * s;
                z = y * s + z * c;
                y = ny;
            }
            case "y" -> {
                float nx = x * c + z * s;
                z = -x * s + z * c;
                x = nx;
            }
            default -> {
                float nx = x * c - y * s;
                y = x * s + y * c;
                x = nx;
            }
        }
        p[0] = x + origin[0];
        p[1] = y + origin[1];
        p[2] = z + origin[2];
    }

    /** Vẽ cả mô hình; x (px) được đổi thành xBase + x * xScale (để kéo võng cho vừa chỗ buộc). */
    void submit(PoseStack pose, SubmitNodeCollector collector, int light, float xBase, float xScale) {
        for (var entry : byTexture.entrySet()) {
            List<Quad> quads = entry.getValue();
            collector.submitCustomGeometry(pose, RenderTypes.entityCutout(VietNam.id(entry.getKey())), (p, vc) -> {
                for (Quad q : quads) {
                    float[] v = q.v();
                    for (int i = 0; i < 4; i++) {
                        vc.addVertex(p, (xBase + v[i * 5] * xScale) / 16.0f, v[i * 5 + 1] / 16.0f, v[i * 5 + 2] / 16.0f)
                                .setColor(0xFFFFFFFF)
                                .setUv(v[i * 5 + 3], v[i * 5 + 4])
                                .setOverlay(OverlayTexture.NO_OVERLAY)
                                .setLight(light)
                                .setNormal(p, q.nx(), q.ny(), q.nz());
                    }
                }
            });
        }
    }
}
